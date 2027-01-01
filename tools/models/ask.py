"""Send one small job to a local or free model.

Examples:
  uv run python tools/models/ask.py --task summarize --privacy public --in page.txt
  uv run python tools/models/ask.py --task classify --privacy private --prompt "Label this: ..."
  uv run python tools/models/ask.py --list
"""
import argparse
import base64
import datetime
import json
import mimetypes
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from vault import vault  # noqa: E402

SECRET_PATTERNS = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "API key": r"\b(?:sk-[A-Za-z0-9_-]{20,}|nvapi-[\w-]{20,}|gsk_\w{20,}|xai-\w{20,}|AIza[\w-]{30,}|gh[pousr]_\w{30,}|lsv2_\w{20,}|hf_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|AQ\.[\w-]{30,}|[0-9a-f]{32}\.\w{12,})",
    "password": r"(?i)\b(?:password|passwd|passcode|otp|cvv)\b\s*(?:is|:|=)\s*\S{3,}",
    "card number": r"\b(?:\d[ -]?){15}\d\b",
}


class Refused(Exception):
    """The request breaks a rule in config/models.yaml."""


def load_config(path=None):
    return yaml.safe_load((path or ROOT / "config" / "models.yaml").read_text(encoding="utf-8"))


def find_secrets(text):
    return [name for name, pattern in SECRET_PATTERNS.items() if re.search(pattern, text)]


def candidates(cfg, task, privacy, provider=None, has_key=None):
    """Return [(provider, model)] to try, in order. Raises Refused when a rule forbids it."""
    has_key = has_key or (lambda name: bool(vault.get(name)))
    spec = cfg["tasks"][task]
    chosen = provider or (None if cfg.get("mode", "auto") == "auto" else cfg["mode"])
    if chosen:
        if chosen not in cfg["providers"]:
            raise Refused(f"Unknown provider '{chosen}'. Choose from: {', '.join(cfg['providers'])}")
        p = cfg["providers"][chosen]
        if p.get("coding_tools_only"):
            raise Refused("The GLM coding plan may only be used inside supported coding tools. "
                          "Start a session with it instead: hive glm  (or hive codex-glm)")
        if privacy not in p["privacy"]:
            raise Refused(f"{chosen} may not receive '{privacy}' data. Use local.")
        if p.get("key") and not has_key(p["key"]):
            raise Refused(f"No key saved for {chosen}. Run: hive inputs")
        if spec["size"] not in p["models"]:
            if spec["size"] == "vision":
                raise Refused(f"{chosen} has no vision model in config/models.yaml")
        order = [chosen]
    else:
        order = spec["order"]
    out = []
    for name in order:
        p = cfg["providers"][name]
        if p.get("coding_tools_only") or privacy not in p["privacy"]:
            continue
        if p.get("paid") and name != chosen:
            continue
        if p.get("key") and not has_key(p["key"]):
            continue
        model = p["models"].get(spec["size"])
        if not model and spec["size"] != "vision":
            model = p["models"].get("small")
        if name == "local" and model and "cloud" in model:
            raise Refused(f"'{model}' runs on Ollama's servers, not on this laptop. Choose a local model in config/models.yaml.")
        if model:
            out.append((name, model))
    if not out:
        raise Refused("No allowed provider is ready for this job. Start Ollama, or run: hive inputs")
    return out


def call(cfg, provider, model, prompt, image=None, opener=urllib.request.urlopen):
    p = cfg["providers"][provider]
    content = prompt
    if image:
        kind = mimetypes.guess_type(str(image))[0] or "image/png"
        data = base64.b64encode(pathlib.Path(image).read_bytes()).decode()
        content = [{"type": "text", "text": prompt},
                   {"type": "image_url", "image_url": {"url": f"data:{kind};base64,{data}"}}]
    headers = {"Content-Type": "application/json", "User-Agent": "hive-agents"}
    if p.get("key"):
        headers["Authorization"] = f"Bearer {vault.get(p['key'])}"
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": content}], **(p.get("extra") or {})}).encode()
    req = urllib.request.Request(p["base_url"] + "/chat/completions", body, headers)
    with opener(req, timeout=cfg["limits"]["timeout_seconds"]) as r:
        reply = json.load(r)
    text = (reply["choices"][0]["message"].get("content") or "").strip()
    if not text:
        raise ValueError("empty answer")
    return text, reply.get("usage") or {}


def log(row):
    """Record counts only. Prompt and answer text are never logged."""
    f = ROOT / "workspace" / "usage" / "ask.jsonl"
    f.parent.mkdir(parents=True, exist_ok=True)
    with f.open("a", encoding="utf-8") as h:
        h.write(json.dumps(row) + "\n")


def run(cfg, task, privacy, prompt, provider=None, image=None):
    limit = cfg["limits"]["max_input_chars"]
    if len(prompt) > limit:
        raise Refused(f"Input has {len(prompt)} characters. The limit is {limit}. Split it first.")
    found = find_secrets(prompt)
    if found:
        raise Refused("This text seems to contain a secret (" + ", ".join(found) + "). Remove it first.")
    errors = []
    for name, model in candidates(cfg, task, privacy, provider):
        start = time.time()
        row = {"time": datetime.datetime.now().isoformat(timespec="seconds"), "task": task,
               "privacy": privacy, "provider": name, "model": model}
        try:
            text, usage = call(cfg, name, model, prompt, image)
            log({**row, "ok": True, "seconds": round(time.time() - start, 1),
                 "in": usage.get("prompt_tokens"), "out": usage.get("completion_tokens")})
            return text, name, model, errors
        except (urllib.error.URLError, OSError, ValueError, KeyError, IndexError) as e:
            reason = f"HTTP {e.code}" if isinstance(e, urllib.error.HTTPError) else type(e).__name__
            errors.append(f"{name}: {reason}")
            log({**row, "ok": False, "error": reason})
    raise RuntimeError("Every allowed provider failed: " + "; ".join(errors))


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    cfg = load_config()
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--task", choices=list(cfg["tasks"]), default="summarize")
    a.add_argument("--privacy", choices=["public", "private", "work"], default="private",
                   help="default is private, which keeps the text on this laptop")
    a.add_argument("--provider")
    a.add_argument("--prompt", default="")
    a.add_argument("--in", dest="infile", type=pathlib.Path)
    a.add_argument("--image", type=pathlib.Path)
    a.add_argument("--list", action="store_true", help="show providers and whether they are ready")
    o = a.parse_args(argv)
    if o.list:
        print(f"mode: {cfg['mode']}")
        for name, p in cfg["providers"].items():
            ready = "no key needed" if not p.get("key") else ("key saved" if vault.get(p["key"]) else "key missing")
            extra = "only through: hive glm" if p.get("coding_tools_only") else "may receive: " + ", ".join(p["privacy"])
            print(f"{name:11} {ready:14} {extra}{'  (paid)' if p.get('paid') else ''}")
        return 0
    prompt = o.prompt + ("\n\n" + o.infile.read_text(encoding="utf-8", errors="replace") if o.infile else "")
    if not prompt.strip():
        a.error("give --prompt or --in")
    try:
        text, name, model, errors = run(cfg, o.task, o.privacy, prompt, o.provider, o.image)
    except (Refused, RuntimeError) as e:
        print(e, file=sys.stderr)
        return 3
    print(text)
    print(f"[{name} / {model}]" + (f" after {'; '.join(errors)}" if errors else ""), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
