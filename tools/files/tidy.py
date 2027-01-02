"""Plan, apply and undo file moves. It never deletes and never replaces a file.

  tidy.py scan  <folder> [--to <folder>]   make a plan from file types (change names in the plan if you like)
  tidy.py apply <plan.json>                do the moves and write a journal
  tidy.py undo  <journal.jsonl>            put everything back
  tidy.py dupes <folder>                   list exact copies
  tidy.py space <folder>                   list the largest items and known caches

Only the folders, quarantine, archive and Telegram outbox named in
modules/personal/04-file-organizer/config.yaml can be changed.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
CONFIG = ROOT / "modules" / "personal" / "04-file-organizer" / "config.yaml"
OUT = ROOT / "workspace" / "p4"
GROUPS = {
    "Documents": "pdf doc docx odt rtf txt md epub", "Sheets": "xls xlsx csv ods", "Slides": "ppt pptx odp",
    "Images": "png jpg jpeg gif webp bmp svg heic", "Video": "mp4 mkv mov avi webm", "Audio": "mp3 wav m4a flac ogg",
    "Archives": "zip rar 7z tar gz", "Installers": "exe msi msix apk iso", "Code": "py js ts json html css ipynb sql yaml",
}
CACHES = {"node_modules", "__pycache__", ".venv", "venv", ".next", "dist", "build", ".gradle", ".m2", "uv-cache", "npm-cache"}
PARTIAL = {".crdownload", ".part", ".partial", ".tmp", ".download"}
MAGIC = {b"MZ": {"exe", "dll", "msi", "scr", "com", "sys"}, b"%PDF": {"pdf"}, b"\x89PNG": {"png"},
         b"\xff\xd8\xff": {"jpg", "jpeg"}}


def settings():
    return yaml.safe_load(CONFIG.read_text(encoding="utf-8"))


def roots():
    cfg = settings()
    places = [*cfg["folders"], cfg["quarantine"]["path"], cfg["archive"]["path"], cfg["telegram"]["outbox"]]
    return [pathlib.Path(p).expanduser().resolve() for p in places]


def guard(path, allowed):
    """Return the real path, or stop if it is outside the allowed folders or inside a Git project."""
    real = pathlib.Path(path).resolve()
    if not any(real != r and real.is_relative_to(r) for r in allowed):
        raise PermissionError(f"Outside the allowed folders: {real}")
    for parent in real.parents:
        if (parent / ".git").exists():
            raise PermissionError(f"Inside a Git project: {real}")
    return real


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 20):
            h.update(block)
    return h.hexdigest()


def mismatch(path):
    """True when the content does not fit the file extension, such as a program named .pdf"""
    with open(path, "rb") as f:
        head = f.read(8)
    ext = path.suffix.lower().lstrip(".")
    for magic, good in MAGIC.items():
        if head.startswith(magic):
            return ext not in good
    return ext in {"pdf", "png", "jpg", "jpeg"} and bool(head)


def scan(folder, dest=None, quarantine=None):
    folder = pathlib.Path(folder).resolve()
    dest = pathlib.Path(dest).resolve() if dest else folder
    moves = []
    for f in sorted(folder.iterdir()):
        if not f.is_file() or f.suffix.lower() in PARTIAL or f.name.startswith((".", "~$")) or f.name == "desktop.ini":
            continue
        ext = f.suffix.lower().lstrip(".")
        target = dest / next((g for g, e in GROUPS.items() if ext in e.split()), "Other")
        why = f"type .{ext}"
        if mismatch(f):
            target = pathlib.Path(quarantine or settings()["quarantine"]["path"]).expanduser()
            why = "content does not match the file name"
        moves.append({"from": str(f), "to": str(target / f.name), "why": why, "bytes": f.stat().st_size})
    return {"made": datetime.datetime.now().isoformat(timespec="seconds"), "moves": moves}


def free_name(path):
    n, out = 1, path
    while out.exists():
        out = path.with_name(f"{path.stem} ({n}){path.suffix}")
        n += 1
    return out


def move(src, dst):
    """Move one file. Across drives the copy is checked before the original is removed."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.drive.lower() == dst.drive.lower():
        os.rename(src, dst)  # on Windows this fails if the target exists
        return
    before = digest(src)
    with open(src, "rb") as a, open(dst, "xb") as b:
        shutil.copyfileobj(a, b)
    shutil.copystat(src, dst)
    if digest(dst) != before:
        raise OSError(f"Copy check failed, original kept: {src}")
    os.remove(src)


def apply(plan, journal, allowed=None):
    allowed = allowed if allowed is not None else roots()
    pairs = [(guard(m["from"], allowed), guard(m["to"], allowed)) for m in plan["moves"]]  # check all before any move
    done = skipped = 0
    journal.parent.mkdir(parents=True, exist_ok=True)
    with journal.open("x", encoding="utf-8") as j:
        for src, dst in pairs:
            if not src.is_file() or src == dst:
                skipped += 1
                continue
            dst = free_name(dst)
            j.write(json.dumps({"from": str(src), "to": str(dst)}) + "\n")
            j.flush()
            os.fsync(j.fileno())
            try:
                move(src, dst)
                done += 1
            except OSError as e:
                skipped += 1
                print(f"Skipped {src}: {e}", file=sys.stderr)
    return done, skipped


def undo(journal, allowed=None):
    allowed = allowed if allowed is not None else roots()
    back = missing = 0
    for line in reversed(journal.read_text(encoding="utf-8").splitlines()):
        m = json.loads(line)
        src, dst = guard(m["from"], allowed), guard(m["to"], allowed)
        if dst.is_file() and not src.exists():
            move(dst, src)
            back += 1
        elif not src.is_file():
            missing += 1
    return back, missing


def dupes(folder):
    sizes, out = {}, {}
    for d, subs, files in os.walk(folder):
        subs[:] = [s for s in subs if s not in CACHES and s != ".git"]
        for n in files:
            p = pathlib.Path(d, n)
            try:
                if not p.is_symlink() and p.stat().st_size:
                    sizes.setdefault(p.stat().st_size, []).append(p)
            except OSError:
                pass
    for group in (g for g in sizes.values() if len(g) > 1):
        for p in group:
            try:
                out.setdefault(digest(p), []).append(str(p))
            except OSError:
                pass
    return [g for g in out.values() if len(g) > 1]


def size(path):
    total = 0
    for d, _, files in os.walk(path):
        for n in files:
            try:
                total += os.lstat(os.path.join(d, n)).st_size
            except OSError:
                pass
    return total


def space(folder):
    rows = []
    for d, subs, _ in os.walk(folder):
        for s in [s for s in subs if s in CACHES]:
            rows.append((size(os.path.join(d, s)), "cache", os.path.join(d, s)))
        subs[:] = [s for s in subs if s not in CACHES and s != ".git"]
    for p in pathlib.Path(folder).iterdir():
        rows.append((size(p) if p.is_dir() else p.stat().st_size, "item", str(p)))
    return sorted(rows, reverse=True)[:30]


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["scan", "apply", "undo", "dupes", "space"])
    p.add_argument("path", type=pathlib.Path)
    p.add_argument("--to")
    a = p.parse_args(argv)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    try:
        if a.command == "scan":
            OUT.mkdir(parents=True, exist_ok=True)
            plan, f = scan(a.path, a.to), OUT / f"plan-{stamp}.json"
            f.write_text(json.dumps(plan, indent=1, ensure_ascii=False), encoding="utf-8")
            print(f"{len(plan['moves'])} moves planned. Nothing has changed.\nPlan: {f}")
        elif a.command == "apply":
            j = OUT / f"journal-{stamp}.jsonl"
            done, skipped = apply(json.loads(a.path.read_text(encoding="utf-8")), j)
            print(f"{done} moved, {skipped} skipped.\nTo undo: uv run python tools/files/tidy.py undo \"{j}\"")
        elif a.command == "undo":
            back, missing = undo(a.path)
            print(f"{back} put back, {missing} not found.")
        elif a.command == "dupes":
            groups = dupes(a.path)
            for g in groups:
                print("\n".join(g) + "\n")
            print(f"{len(groups)} groups of exact copies. Nothing has changed.")
        else:
            for n, kind, path in space(a.path):
                print(f"{n / 1e9:8.2f} GB  {kind:5}  {path}")
    except (PermissionError, OSError, KeyError, ValueError) as e:
        print(f"Stopped: {e}", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
