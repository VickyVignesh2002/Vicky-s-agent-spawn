"""Separate memory for each module, with sharing rules from config/rag.yaml.

  uv run python tools/rag/rag.py add    --module r2 notes.md --source https://example.com
  uv run python tools/rag/rag.py search --module r2 "vector database limits"
  uv run python tools/rag/rag.py sources --module r2
  uv run python tools/rag/rag.py delete --module r2 --id 3

Finds passages by exact words (SQLite) and by meaning (bge-m3 in Ollama, when it is running).
Reads text and Markdown. Convert PDF or Word files to text first.
"""
import argparse
import array
import datetime
import hashlib
import json
import math
import pathlib
import re
import sqlite3
import sys
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
STORE = ROOT / "workspace" / "rag"
OLLAMA = "http://127.0.0.1:11434/api/embed"


def config():
    return yaml.safe_load((ROOT / "config" / "rag.yaml").read_text(encoding="utf-8"))


def access(cfg, module):
    """Map of collection -> 'all' or 'facts' that this module may search."""
    if module not in cfg["collections"] or module.startswith("shared-"):
        raise PermissionError(f"Unknown module '{module}'")
    out = {module: "all"}
    for name, c in cfg["collections"].items():
        level = c["readers"].get(module) or c["readers"].get("*")
        if level and name != module:
            out[name] = level
    return out


def connect(collection, store=None):
    store = store or STORE
    store.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(store / f"{collection}.db")
    db.executescript("""
      create table if not exists sources(id integer primary key, title text, url text, kind text,
        trust text, added text, hash text unique);
      create table if not exists chunks(id integer primary key, source_id integer, body text, vec blob);
      create virtual table if not exists words using fts5(body, content='chunks', content_rowid='id');
    """)
    return db


def split(text, size, overlap):
    """Split at headings, then by size. Keeps the heading with each piece."""
    parts, out = re.split(r"(?m)^(?=#{1,6} )", text), []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        head = part.splitlines()[0] if part.startswith("#") else ""
        start = 0
        while start < len(part):
            piece = part[start:start + size]
            out.append(piece if start == 0 or not head else f"{head}\n{piece}")
            if start + size >= len(part):
                break
            start += size - overlap
    return out


def embed(texts, opener=urllib.request.urlopen):
    """Return vectors, or None when the local model is not available."""
    body = json.dumps({"model": "bge-m3", "input": texts}).encode()
    try:
        req = urllib.request.Request(OLLAMA, body, {"Content-Type": "application/json"})
        with opener(req, timeout=120) as r:
            return json.load(r)["embeddings"]
    except (OSError, KeyError, ValueError):
        return None


def add(module, text, title, url="", kind="text", trust="untrusted", collection=None, approved=False, store=None,
        embedder=embed):
    cfg = config()
    access(cfg, module)
    target = collection or module
    if target != module:
        if not target.startswith("shared-") or target not in cfg["collections"]:
            raise PermissionError("A module can write only to its own memory or to a shared one.")
        if not approved:
            raise PermissionError("Shared memory needs --approved, after the quality gate has passed.")
    if kind == "fact" and len(text) > 300:
        raise ValueError("A fact must be 300 characters or fewer.")
    db = connect(target, store)
    digest = hashlib.sha256(text.encode()).hexdigest()
    row = db.execute("select id from sources where hash=?", (digest,)).fetchone()
    if row:
        return row[0], 0
    s = cfg["search"]
    pieces = split(text, s["chunk_chars"], s["overlap_chars"])
    if not pieces:
        raise ValueError("There is no text to save.")
    vectors = embedder(pieces) or [None] * len(pieces)
    with db:
        sid = db.execute("insert into sources(title,url,kind,trust,added,hash) values(?,?,?,?,?,?)",
                         (title, url, kind, trust, datetime.date.today().isoformat(), digest)).lastrowid
        for body, vec in zip(pieces, vectors):
            blob = array.array("f", vec).tobytes() if vec else None
            cid = db.execute("insert into chunks(source_id,body,vec) values(?,?,?)", (sid, body, blob)).lastrowid
            db.execute("insert into words(rowid,body) values(?,?)", (cid, body))
    db.close()
    return sid, len(pieces)


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / ((math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))) or 1)


def search(module, query, store=None, embedder=embed, limit=None):
    cfg = config()
    limit = limit or cfg["search"]["passages"]
    terms = " OR ".join(f'"{t}"' for t in re.findall(r"\w+", query))
    vec = embedder([query])
    scores, rows = {}, {}
    for name, level in access(cfg, module).items():
        if not ((store or STORE) / f"{name}.db").exists():
            continue
        db = connect(name, store)
        only = " and s.kind='fact'" if level == "facts" else ""
        cols = "c.id, c.body, s.id, s.title, s.url, s.added, s.trust"
        word_hits = db.execute(f"select {cols} from words w join chunks c on c.id=w.rowid join sources s on s.id=c.source_id "
                               f"where words match ?{only} order by bm25(words) limit 30", (terms,)).fetchall() if terms else []  # nosec B608, no user text in the SQL
        ranked = [word_hits]
        if vec:
            near = []
            for r in db.execute(f"select {cols}, c.vec from chunks c join sources s on s.id=c.source_id "
                                f"where c.vec is not null{only}"):  # nosec B608
                v = array.array("f")
                v.frombytes(r[-1])
                sim = cosine(vec[0], v)
                if sim >= 0.35:
                    near.append((sim, r[:-1]))
            ranked.append([r for _, r in sorted(near, key=lambda x: -x[0])[:30]])
        for hits in ranked:
            for rank, r in enumerate(hits):
                key = (name, r[0])
                rows[key] = r
                scores[key] = scores.get(key, 0) + 1 / (60 + rank)
        db.close()
    best = sorted(scores, key=lambda k: -scores[k])[:limit]
    return [{"ref": f"{k[0]}:{rows[k][2]}", "title": rows[k][3], "url": rows[k][4], "added": rows[k][5],
             "trust": rows[k][6], "text": rows[k][1]} for k in best], bool(vec)


def sources(module, store=None):
    access(config(), module)
    db = connect(module, store)
    rows = db.execute("select s.id,s.title,s.url,s.kind,s.added,count(c.id) from sources s "
                      "left join chunks c on c.source_id=s.id group by s.id").fetchall()
    db.close()
    return rows


def delete(module, sid, store=None):
    access(config(), module)
    db = connect(module, store)
    with db:
        for cid, body in db.execute("select id,body from chunks where source_id=?", (sid,)).fetchall():
            db.execute("insert into words(words,rowid,body) values('delete',?,?)", (cid, body))
        db.execute("delete from chunks where source_id=?", (sid,))
        n = db.execute("delete from sources where id=?", (sid,)).rowcount
    db.close()
    return n


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["add", "search", "sources", "delete"])
    p.add_argument("text", nargs="?", help="file to add, or words to search")
    p.add_argument("--module", required=True)
    p.add_argument("--source", default="", help="link the text came from")
    p.add_argument("--title")
    p.add_argument("--kind", choices=["text", "fact"], default="text")
    p.add_argument("--trust", choices=["untrusted", "checked", "mine", "model"], default="untrusted")
    p.add_argument("--to", help="shared-knowledge, shared-entities or shared-profile")
    p.add_argument("--approved", action="store_true")
    p.add_argument("--id", type=int)
    a = p.parse_args(argv)
    try:
        if a.command == "add":
            path = pathlib.Path(a.text or p.error("give a file"))
            sid, n = add(a.module, path.read_text(encoding="utf-8"), a.title or path.name, a.source, a.kind, a.trust,
                         a.to, a.approved)
            print(f"Saved as source {sid}, {n} passages." if n else f"Already saved as source {sid}.")
        elif a.command == "search":
            hits, meaning = search(a.module, a.text or p.error("give words to search"))
            if not meaning:
                print("(Exact words only. Start Ollama with bge-m3 for search by meaning.)\n")
            print("\n\n".join(f"[{h['ref']}] {h['title']} | {h['url']} | {h['added']} | {h['trust']}\n{h['text']}"
                              for h in hits) or "Nothing found. Say so, and do not guess.")
        elif a.command == "sources":
            for r in sources(a.module):
                print(" | ".join(str(x) for x in r))
        else:
            print("Deleted." if delete(a.module, a.id or p.error("give --id")) else "No such source.")
    except (PermissionError, ValueError, OSError) as e:
        print(e, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
