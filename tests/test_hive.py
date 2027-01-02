import datetime
import json
import pathlib
import re
import subprocess
import sys
import threading
import urllib.error
import urllib.request

import pytest
import yaml

from build import check, sync
from files import tidy
from gate import check_citations as cite, safe_fetch, tex_clean
from launch import launch
from models import ask
from rag import rag
from vault import input_server, vault

ROOT = pathlib.Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def fake_store(monkeypatch):
    """Never touch the real password store in tests."""
    data = {}
    monkeypatch.setattr(vault.keyring, "get_password", lambda s, n: data.get(n))
    monkeypatch.setattr(vault.keyring, "set_password", lambda s, n, v: data.__setitem__(n, v))
    monkeypatch.setattr(vault.keyring, "delete_password", lambda s, n: data.pop(n))
    return data


# --- structure -------------------------------------------------------------
def test_modules_fit_together():
    assert check.problems() == []


def test_use_case_page_is_up_to_date():
    from build import usecases
    mods = usecases.load()
    assert len(mods) == 19
    for m in mods:
        assert m["steps"] - {"gate", "main"} <= m["used"] <= m["steps"] | {"main"}, m["id"]
    assert usecases.PAGE.read_text(encoding="utf-8") == usecases.build(), "Run: uv run python tools/build/usecases.py"


def test_nineteen_modules_and_both_engines():
    want = sync.build()
    assert len(list((ROOT / "modules").glob("*/*/MODULE.md"))) == 19
    for kind in (".claude/skills/", ".agents/skills/"):
        assert sum(k.startswith(kind) for k in want) == 21


def test_codex_agents_are_valid_toml():
    import tomllib
    for rel, text in sync.build().items():
        if rel.endswith(".toml"):
            assert set(tomllib.loads(text)) == {"name", "description", "developer_instructions"}


def test_readers_of_outside_text_cannot_act():
    for name in ("hive-reader", "hive-mail-reader", "hive-researcher"):
        tools = sync.parts(ROOT / "agents" / "shared" / f"{name}.md")[0]["tools"]
        assert not re.search(r"\b(Bash|Write|Edit|PowerShell|Agent)\b|send|reply|forward|trash|delete|draft", tools)


# --- vault -----------------------------------------------------------------
def test_status_never_shows_a_key(capsys):
    vault.put("GROQ_API_KEY", "gsk_verysecretvalue")
    vault.main(["status"])
    out = capsys.readouterr().out
    assert "saved" in out and "verysecret" not in out


@pytest.mark.parametrize("name,value", [("NOPE", "x"), ("GROQ_API_KEY", " "), ("GROQ_API_KEY", "two words")])
def test_bad_keys_are_refused(name, value):
    with pytest.raises(ValueError):
        vault.put(name, value)


# --- model selector --------------------------------------------------------
CFG = ask.load_config()


def test_private_text_stays_local():
    for privacy in ("private", "work"):
        for task in CFG["tasks"]:
            assert {p for p, _ in ask.candidates(CFG, task, privacy, has_key=lambda n: True)} == {"local"}


@pytest.mark.parametrize("provider,privacy,words", [
    ("nvidia", "private", "may not receive"), ("glm", "public", "hive glm"), ("what", "public", "Unknown")])
def test_rules_are_enforced(provider, privacy, words):
    with pytest.raises(ask.Refused, match=words):
        ask.candidates(CFG, "draft", privacy, provider, has_key=lambda n: True)


def test_auto_skips_paid_and_missing_keys():
    cfg = json.loads(json.dumps(CFG, default=str))
    cfg["providers"]["groq"]["paid"] = True
    assert "groq" not in {p for p, _ in ask.candidates(cfg, "draft", "public", has_key=lambda n: True)}
    assert {p for p, _ in ask.candidates(CFG, "draft", "public", has_key=lambda n: False)} == {"local"}
    assert ask.candidates(cfg, "draft", "public", "groq", has_key=lambda n: True)[0][0] == "groq"


def test_ollama_cloud_models_do_not_count_as_local():
    cfg = json.loads(json.dumps(CFG, default=str))
    cfg["providers"]["local"]["models"]["small"] = "glm-5:cloud"
    with pytest.raises(ask.Refused, match="not on this laptop"):
        ask.candidates(cfg, "classify", "private")


def test_secrets_are_blocked_before_any_call(monkeypatch):
    monkeypatch.setattr(ask, "call", lambda *a, **k: pytest.fail("a call was made"))
    for text in ("password: hunter22", "key gsk_" + "a" * 30, "4111 1111 1111 1111"):
        with pytest.raises(ask.Refused, match="secret"):
            ask.run(CFG, "summarize", "private", text)


def test_fallback_goes_to_the_next_provider(monkeypatch):
    vault.put("GROQ_API_KEY", "a"), vault.put("NVIDIA_API_KEY", "b")
    rows = []
    monkeypatch.setattr(ask, "log", rows.append)

    def call(cfg, provider, *a, **k):
        if provider == "groq":
            raise urllib.error.HTTPError("u", 429, "busy", {}, None)
        return "answer", {}
    monkeypatch.setattr(ask, "call", call)
    text, provider, _, errors = ask.run(CFG, "summarize", "public", "a long public page")
    assert (text, provider, errors) == ("answer", "nvidia", ["groq: HTTP 429"])
    assert "public page" not in json.dumps(rows)


# --- launcher --------------------------------------------------------------
def test_dry_run_hides_key_values(capsys):
    vault.put("GLM_API_KEY", "glmsecret")
    for engine in ("glm", "codex-glm"):
        launch.main([engine, "--dry-run"])
    out = capsys.readouterr()
    assert "glmsecret" not in out.out + out.err


def test_plain_claude_is_unchanged():
    assert launch.build("claude") == (["claude"], {})


def test_trace_needs_a_key():
    with pytest.raises(SystemExit):
        launch.build("claude", trace=True)


def test_glm_countdown(monkeypatch, tmp_path):
    monkeypatch.setattr(launch, "ROOT", tmp_path)
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "models.yaml").write_text("engines: {glm: {until: '2027-03-27'}}")
    assert launch.glm_days_left(datetime.date(2027, 3, 26)) == 1
    (tmp_path / "config" / "profile.local.yaml").write_text("glm_plan_until: '2027-03-31'")
    assert launch.glm_days_left(datetime.date(2027, 3, 26)) == 5


# --- input page ------------------------------------------------------------
def test_page_has_every_key_and_loads_nothing_from_outside():
    page = (ROOT / "input.html").read_text(encoding="utf-8")
    assert set(re.findall(r'data-key="(\w+)"', page)) == set(vault.KEYS)
    assert not re.search(r'<(?:script|img|iframe)[^>]+src=|<link|@import', page)
    assert page.count('type="password"') == len(vault.KEYS)


@pytest.fixture
def server(monkeypatch, tmp_path):
    monkeypatch.setattr(input_server, "PROFILE", tmp_path / "profile.local.yaml")
    s, token = input_server.make_server()
    threading.Thread(target=s.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{s.server_port}", token, tmp_path / "profile.local.yaml"
    s.shutdown()


def post(url, token, body, host=None):
    headers = {"X-Hive-Token": token, **({"Host": host} if host else {})}
    try:
        with urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode(), headers), timeout=5) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, {}


def test_saving_keys_and_answers(server, fake_store):
    url, token, profile = server
    code, reply = post(url + "/save", token, {"keys": {"GROQ_API_KEY": "gsk_abc", "BAD": "x"},
                                            "answers": {"claude_plan": "Pro", "oops": "nvapi-123"}})
    assert code == 200 and reply["saved"] == ["GROQ_API_KEY"] and len(reply["problems"]) == 2
    assert fake_store["GROQ_API_KEY"] == "gsk_abc" and "gsk_abc" not in json.dumps(reply)
    text = profile.read_text(encoding="utf-8")
    assert yaml.safe_load(text) == {"claude_plan": "Pro"} and "gsk_" not in text


def test_other_websites_cannot_use_the_page(server):
    url, token, _ = server
    assert post(url + "/status", "wrong", {})[0] == 403
    assert post(url + "/status", token, {}, host="evil.example")[0] == 403
    with urllib.request.urlopen(url + "/", timeout=5) as r:
        assert token not in r.read().decode()


# --- memory ----------------------------------------------------------------
def fake_embed(texts):
    return None


def test_sharing_rules(tmp_path):
    kw = {"store": tmp_path, "embedder": fake_embed}
    rag.add("p2", "Salary account statement with the zebra balance", "statement", **kw)
    rag.add("p2", "Zebra storage renews on 5 March", "renewal", kind="fact", **kw)
    find = lambda m: {h["title"] for h in rag.search(m, "zebra", tmp_path, fake_embed)[0]}
    assert find("p2") == {"statement", "renewal"}
    assert find("p5") == {"renewal"}
    assert find("p6") == set()


def test_shared_memory_needs_approval(tmp_path):
    with pytest.raises(PermissionError):
        rag.add("r2", "x", "t", collection="shared-knowledge", store=tmp_path, embedder=fake_embed)
    with pytest.raises(PermissionError):
        rag.add("r2", "x", "t", collection="p2", approved=True, store=tmp_path, embedder=fake_embed)
    with pytest.raises(PermissionError):
        rag.search("shared-profile", "x", tmp_path, fake_embed)


def test_delete_and_duplicates(tmp_path):
    kw = {"store": tmp_path, "embedder": lambda t: [[1.0, 0.0]] * len(t)}
    sid, n = rag.add("r2", "# Heading\nunique walrus text", "a", **kw)
    assert n == 1 and rag.add("r2", "# Heading\nunique walrus text", "b", **kw) == (sid, 0)
    assert rag.search("r2", 'walrus "quote', tmp_path, kw["embedder"])[0]
    assert rag.delete("r2", sid, tmp_path) == 1
    assert rag.search("r2", "walrus", tmp_path, kw["embedder"])[0] == []


def test_long_text_is_split_with_its_heading():
    parts = rag.split("# Title\n" + "word " * 1000, 2000, 200)
    assert len(parts) > 2 and all(p.startswith("# Title") for p in parts)


# --- citations -------------------------------------------------------------
def test_citation_states():
    pages = {"https://a.example/1": ("ok", "<p>The limit is fifty requests each day.</p>"), "https://a.example/2": ("dead", "")}
    md = ('Says "the limit is fifty requests each day" [a](https://a.example/1).\n'
          'Says "the limit is ninety requests each day" [a](https://a.example/1).\n[b](https://a.example/2)')
    assert [s for _, _, s in cite.check(md, pages.get)] == ["ok", "quote missing", "dead"]


def test_home_network_is_never_opened():
    for url in ("http://127.0.0.1:11434/", "http://localhost/", "http://192.168.1.1/", "http://169.254.169.254/"):
        assert cite.fetch(url)[0] == "cannot open"


# --- files -----------------------------------------------------------------
def test_apply_and_undo_keep_every_file(tmp_path):
    box = tmp_path / "box"
    (box / "Documents").mkdir(parents=True)
    (box / "a.txt").write_text("new")
    (box / "Documents" / "a.txt").write_text("old")
    (box / "fake.pdf").write_bytes(b"MZ program")
    (box / "half.crdownload").write_text("x")
    plan = tidy.scan(box, quarantine=box / "Quarantine")
    assert {pathlib.Path(m["to"]).parent.name for m in plan["moves"]} == {"Documents", "Quarantine"}
    journal = tmp_path / "j.jsonl"
    assert tidy.apply(plan, journal, [box]) == (2, 0)
    assert (box / "Documents" / "a.txt").read_text() == "old" and (box / "Documents" / "a (1).txt").read_text() == "new"
    assert tidy.undo(journal, [box]) == (2, 0)
    assert (box / "a.txt").read_text() == "new" and (box / "fake.pdf").exists()


def test_nothing_moves_when_one_path_is_not_allowed(tmp_path):
    box, out = tmp_path / "box", tmp_path / "out"
    box.mkdir(), out.mkdir()
    (box / "a.txt").write_text("a"), (out / "b.txt").write_text("b")
    (box / "repo" / ".git").mkdir(parents=True), (box / "repo" / "c.txt").write_text("c")
    good = {"from": str(box / "a.txt"), "to": str(box / "x" / "a.txt")}
    for bad in ({"from": str(out / "b.txt"), "to": str(box / "b.txt")}, {"from": str(box / "a.txt"), "to": str(box / ".." / "out" / "a.txt")},
                {"from": str(box / "repo" / "c.txt"), "to": str(box / "c.txt")}):
        with pytest.raises(PermissionError):
            tidy.apply({"moves": [good, bad]}, tmp_path / "j", [box])
        assert (box / "a.txt").exists()


def test_exact_copies_only(tmp_path):
    for n, t in {"a": "same", "b": "same", "c": "diff"}.items():
        (tmp_path / n).write_text(t)
    assert [sorted(pathlib.Path(p).name for p in g) for g in tidy.dupes(tmp_path)] == [["a", "b"]]


# --- text and links from strangers ---
SKILLS = pathlib.Path(__file__).resolve().parents[1] / "modules/research/01-literature-review/skills"


def skill_script(monkeypatch, skill, name):
    import importlib
    import types
    monkeypatch.syspath_prepend(str(SKILLS / skill / "scripts"))
    fake = types.SimpleNamespace(Session=lambda: types.SimpleNamespace(headers={}), RequestException=OSError,
                                 exceptions=types.SimpleNamespace(RequestException=OSError, Timeout=TimeoutError))
    monkeypatch.setitem(sys.modules, "requests", fake)
    return importlib.import_module(name)


@pytest.mark.parametrize("address", ["127.0.0.1", "10.0.0.1", "192.168.1.1", "169.254.169.254", "100.64.0.1", "0.0.0.0", "224.0.0.1",
                                     "::1", "::ffff:127.0.0.1", "fe80::1%3", "fd00::1", "64:ff9b::7f00:1", "2002:7f00:1::"])
def test_private_addresses_are_refused(address):
    assert not safe_fetch.is_public(address)


def test_public_addresses_are_allowed():
    assert safe_fetch.is_public("1.1.1.1") and safe_fetch.is_public("2606:4700:4700::1111")


def test_fetch_checks_each_redirect_and_stops_at_the_limit(monkeypatch):
    import http.server
    seen = []

    class Site(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            seen.append((self.headers["Host"], self.path))
            self.send_response(302 if self.path == "/go" else 200)
            if self.path == "/go":
                self.send_header("Location", f"http://127.0.0.1:{port}/secret")
            self.end_headers()
            self.wfile.write(b"x" * 5000)

        def log_message(self, *a):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Site)
    port = srv.server_port
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    real = safe_fetch.resolve
    monkeypatch.setattr(safe_fetch, "resolve", lambda h, p: ["127.0.0.1"] if h == "site.test" else real(h, p))
    try:
        page = safe_fetch.fetch(f"http://site.test:{port}/big", limit=1000)
        assert (page.status, len(page.text)) == (200, 1000)
        with pytest.raises(ValueError):
            safe_fetch.fetch(f"http://site.test:{port}/go")
    finally:
        srv.shutdown()
        srv.server_close()
    assert seen == [(f"site.test:{port}", "/big"), (f"site.test:{port}", "/go")]


def test_tex_commands_are_removed_and_accents_stay():
    for good in (r"Schr{\"o}dinger \& {DNA}", r"{\'E}cole", r"$\alpha$-helix", r"Ko{\c c}"):
        assert tex_clean.clean(good) == good
    for bad in (r"\input{/etc/passwd}", r"\\input{x}", r"\^^5cinput{x}", r"^^5cinput{x}", r"\i}nput{x}", r"\i\}nput{x}", r"\i\nput{x}",
                r"\immediate\write18{calc}", "\\in\nput{x}", "a}, note = {b"):
        out = tex_clean.clean(bad)
        assert set(re.findall(r"\\([A-Za-z]+)", out)) <= tex_clean.COMMANDS and "^^" not in out
        assert out.count("{") == out.count("}") and not re.match(r"[^{]*}", out), out


def test_tex_cleaning_holds_for_random_input():
    import random
    rng = random.Random(1)
    parts = ["\\", "{", "}", "^", "i", "nput", "input", "5c", " ", "\n", "c", "'", "write18", "%"]
    for _ in range(20000):
        out = tex_clean.clean("".join(rng.choices(parts, k=9)))
        assert "^^" not in out and out.count("{") == out.count("}")
        assert set(re.findall(r"\\([A-Za-z]+)", re.sub(r"\\[^A-Za-z]", " ", out))) <= tex_clean.COMMANDS, out


def test_skill_scripts_clean_web_data(monkeypatch):
    common = skill_script(monkeypatch, "sci-citation-management", "_common")
    evil = {"title": r"A \input{secret}", "year": 2026}
    assert "\\input" not in common.render_entry("article", "k", evil)
    assert "\\input" in common.render_entry("article", "k", evil, trusted=True)     # the user's own file is left alone
    search = skill_script(monkeypatch, "sci-literature-review", "search_databases")
    out = search.format_search_results([{"type": "article{x,}\n@preamble", "title": r"\input{s}", "year": 2026, "volume": 3}], "bibtex")
    assert out.startswith("@misc{") and "\\input" not in out and "preamble" not in out and "volume = {3}" in out
    assert search.format_search_results([{"type": "journal-article", "title": "T"}], "bibtex").startswith("@article{")


def test_skill_scripts_do_not_open_private_links(monkeypatch, capsys):
    meta = skill_script(monkeypatch, "sci-citation-management", "extract_metadata").MetadataExtractor()
    meta.session.headers["User-Agent"] = "t"
    assert meta.extract_from_url("http://127.0.0.1:11434/api/tags") is None
    assert "Not a public address" in capsys.readouterr().err
    assert skill_script(monkeypatch, "sci-literature-review", "verify_citations").CitationVerifier().verify_url("http://localhost/") == (False, 0)


def test_formatter_cleans_by_default_and_reports_it(monkeypatch, tmp_path, capsys):
    fmt = skill_script(monkeypatch, "sci-citation-management", "format_bibtex")
    bib = tmp_path / "a.bib"
    bib.write_text(r"""@article{k1, title = {\input{secret} {DNA} and Schr{\"o}dinger}, doi = {\indoi:put{secret}}, year = {2026}}
@article{k2, title = {Plain title}, doi = {https://doi.org/10.1/x}, year = {2025}}""", encoding="utf-8")
    out = fmt.BibTeXFormatter().format_file(str(bib))
    assert "\\input" not in out and r'{DNA} and Schr{\"o}dinger' in out and "{10.1/x}" in out
    err = capsys.readouterr().err
    assert "Cleaned k1: title, doi" in err and "Cleaned k2" not in err
    kept = fmt.BibTeXFormatter(trusted=True).format_file(str(bib))
    assert r"\input{secret} {DNA}" in kept and r"\indoi:put" in kept      # opt-out keeps text and joins nothing


def test_markdown_export_escapes_web_text(monkeypatch):
    search = skill_script(monkeypatch, "sci-literature-review", "search_databases")
    bad = {"title": "T\n\n# Fake ![x](http://127.0.0.1/)", "authors": "A_B", "year": 2026, "source": "s", "abstract": r"$\input{s}$ <script> [@k]",
           "doi": "10.1/x](http://evil.test) [", "url": "javascript:alert(1)", "citations": 0}
    good = {"title": "Plain", "doi": "10.1002/(SICI)1097", "url": "https://a.test/b_c?d=1"}
    out = search.format_search_results([bad, good], "markdown")
    assert "\n# Fake" not in out and r"\!\[x\]" in out and r"\$\\input\{s\}\$ \<script\> \[\@k\]" in out
    assert not re.search(r"(?<!\\)\]\(http://evil", out) and "**URL**: javascript:alert(1)" in out and "**Citations**: 0" in out
    assert "(https://doi.org/10.1002/%28SICI%291097)" in out and "<https://a.test/b_c?d=1>" in out


def test_only_known_math_runs():
    for good in (r"\frac{a}{b} \leq \sum_{i=1}^{n} x_i", r"\begin{pmatrix}1 & 2 \\\\ 3 & 4\end{pmatrix}", r"\text{loss} = \hat{y}\,\%", "x^2"):
        assert tex_clean.safe_math(good), good
    for bad in (r"\input{x}", r"\begin{input}{x}", r"\begin {input}", r"\csname input\endcsname", r"^^5cinput{x}", r"\def\a{b}", r"\write18{x}",
                r"\openin1=x", r"\x5cinput", r"\UseName{input}"):
        assert not tex_clean.safe_math(bad), bad


def test_document_filter_covers_header_body_and_references():
    evil, ok = r"\input{s}", r"\alpha"
    doc = {"pandoc-api-version": [1, 23], "meta": {"header-includes": {"t": "MetaBlocks", "c": []}, "title": {"t": "MetaInlines", "c": [{"t": "Math", "c": [{"t": "InlineMath"}, evil]}]}},
           "blocks": [{"t": "Para", "c": [{"t": "RawInline", "c": ["latex", evil]}, {"t": "Math", "c": [{"t": "InlineMath"}, ok]}]},
                      {"t": "RawBlock", "c": ["tex", evil]}, {"t": "RawBlock", "c": ["tex", r"\newpage"]},
                      {"t": "CodeBlock", "c": [["", [], []], "a\n\\end{verbatim}" + evil]}, {"t": "CodeBlock", "c": [["", [], []], "print(1)"]}]}
    changed = []
    out = tex_clean.safe_document(doc, changed)
    assert changed == ["header-includes"] + [evil] * 3 and "header-includes" not in out["meta"]
    assert [b["t"] for b in out["blocks"]] == ["Para", "LineBlock", "RawBlock", "LineBlock", "CodeBlock"]
    assert [x["t"] for x in out["blocks"][0]["c"]] == ["Code", "Math"] and out["meta"]["title"]["c"][0]["t"] == "Code"


@pytest.mark.parametrize("script", ["number_lines", "batch_prepare"])
def test_docx_reader_limits_nested_text(monkeypatch, tmp_path, script):
    import importlib
    import zipfile
    monkeypatch.syspath_prepend(str(SKILLS.parents[2] / "personal/08-survey-interview/skills/ali-interview-mapper/scripts"))
    mod = importlib.import_module(script)

    def docx(depth, text):
        path = tmp_path / f"{depth}.docx"
        body = "<w:p>" * depth + f"<w:r><w:t>{text}</w:t></w:r>" + "</w:p>" * depth
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("word/document.xml", f'<w:document xmlns:w="{mod._W_NS}"><w:body>{body}</w:body></w:document>')
        return path

    assert mod.read_docx(docx(2, "hello")) == "hello\nhello"
    with pytest.raises(mod.DocxError, match="nested"):
        mod.read_docx(docx(17, "x"))
    monkeypatch.setattr(mod, "MAX_DOCX_TEXT_CHARS", 1000)
    with pytest.raises(mod.DocxError, match="exceeds the limit"):
        mod.read_docx(docx(3, "x" * 400))


def test_no_inline_latex_survives_to_join_its_neighbour():
    def raw(x):
        return {"t": "RawInline", "c": ["tex", x]}
    for parts in ([raw(r"\i"), {"t": "Str", "c": "nput secret"}], [raw(r"\i"), raw("nput secret")], [raw("^"), raw("^5cinput secret")],
                  [raw(r"\textbf{x}")], [raw(r"\newpage")]):
        out = tex_clean.safe_document([{"t": "Para", "c": parts}], [])
        assert "RawInline" not in json.dumps(out)
    assert not tex_clean.safe_math("x\\")       # a formula cannot end in half a command
    assert tex_clean.safe_document([{"t": "RawBlock", "c": ["tex", r"\newpage \i"]}], [])[0]["t"] == "LineBlock"


def test_glm_session_does_not_load_personal_claude_data(monkeypatch, tmp_path):
    monkeypatch.setattr(launch, "GLM_HOME", tmp_path / "glm")
    monkeypatch.setattr(launch, "need", lambda n: "k")
    _, env = launch.build("glm")
    assert env["CLAUDE_CONFIG_DIR"] == str(tmp_path / "glm") and env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] == "1"
    assert "CLAUDE_CONFIG_DIR" not in launch.build("claude")[1]
    with pytest.raises(SystemExit):
        launch.build("glm", trace=True)


@pytest.mark.parametrize("key", ["AQ." + "Ab8RN6Jj" * 6, "0123456789abcdef" * 2 + ".Ab1Cd2Ef3Gh4Ij5K"])
def test_new_key_shapes_are_recognised(key):
    assert ask.find_secrets(f"my key is {key}") == ["API key"]


@pytest.mark.parametrize("script", sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "tools").glob("*/*.py")
                                          if p.name != "__init__.py"))
def test_script_loads_when_started_directly(script):
    """`python tools/x/y.py` puts tools/x first on the path, unlike pytest. `hive inputs` broke that way."""
    path = ROOT / script
    code = "import runpy,sys; sys.path[0]=sys.argv[1]; runpy.run_path(sys.argv[2], run_name='loaded')"
    r = subprocess.run([sys.executable, "-c", code, str(path.parent), str(path)], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stderr


def test_trace_uses_the_langsmith_region_from_the_profile(monkeypatch):
    vault.put("LANGSMITH_API_KEY", "lsv2_test")
    monkeypatch.setattr(launch, "profile", lambda: {"langsmith_endpoint": "https://aws.api.smith.langchain.com/"})
    assert launch.build("claude", trace=True)[1]["LANGSMITH_ENDPOINT"] == "https://aws.api.smith.langchain.com"
    monkeypatch.setattr(launch, "profile", lambda: {})
    assert launch.build("claude", trace=True)[1]["LANGSMITH_ENDPOINT"] == "https://api.smith.langchain.com"
    monkeypatch.setattr(launch, "profile", lambda: {"langsmith_endpoint": "https://evil.example/api.smith.langchain.com"})
    with pytest.raises(SystemExit):
        launch.build("claude", trace=True)


def test_hugging_face_keys_are_found_as_secrets():
    assert ask.find_secrets("token hf_" + "a" * 34) == ["API key"]
