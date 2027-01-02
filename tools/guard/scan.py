"""Look for keys and private data before anything reaches GitHub.

  uv run python tools/guard/scan.py --staged        what the next commit would add (Git runs this)
  uv run python tools/guard/scan.py --push          what a push would send (Git runs this)
  uv run python tools/guard/scan.py --range A..B    every commit in a range, also lines removed later
  uv run python tools/guard/scan.py --tree          every file in Git
  uv run python tools/guard/scan.py --health        full safety check (hive check)

Findings show the file and the kind of problem. They never show the key or the private word.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from guard import rules  # noqa: E402

BIG = 5_000_000
DIFF = ("--no-color", "--no-ext-diff", "--no-textconv", "--text", "--diff-filter=d")


def git(*args, cwd=None):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=cwd or rules.ROOT, capture_output=True)
    if r.returncode:
        raise RuntimeError(f"git {args[0]} failed: " + r.stderr.decode("utf-8", "replace").strip()[:200])
    return r.stdout.decode("utf-8", "replace")


def check_text(where, text, words):
    text = text.replace("\0", "")      # so text saved as UTF-16 is read too
    bad = [f"{where}: {kind}" for kind in rules.find_keys(text)]
    if rules.count_private(text, words):
        bad.append(f"{where}: private word from your local list")
    return bad


def check_path(path):
    return [f"{path}: this file must stay on your laptop"] if re.search(rules.NOT_IN_GIT, path) else []


def scan_diff(text, words, label=""):
    """Check the added lines of a diff, file by file."""
    bad, path, added, inside = [], None, [], False

    def done():
        if path:
            bad.extend(check_path(path) + check_text(label + path, "\n".join(added), words))

    for line in text.split("\n"):
        if line.startswith("diff --git "):
            done()
            path, added, inside = line.rsplit(" b/", 1)[-1].strip('"'), [], False
        elif line.startswith("@@"):
            inside = True
        elif inside and line.startswith("+"):      # before the first @@, "+++" is only the file name
            added.append(line[1:])
    done()
    return bad


def scan_staged(cwd=None, words=None):
    words = rules.private_words() if words is None else words
    return scan_diff(git("diff", "--cached", *DIFF, cwd=cwd), words)


def scan_commits(commits, cwd=None, words=None):
    words, bad = rules.private_words() if words is None else words, []
    for c in commits:
        people = git("show", "-s", "--format=%an %ae %cn %ce%n%B", c, cwd=cwd)
        bad += check_text(f"{c[:7]} author or message", people, words)
        bad += scan_diff(git("show", "--format=", *DIFF, "-m", c, cwd=cwd), words, c[:7] + " ")
    return bad


def scan_push(lines, cwd=None, words=None):
    bad = []
    for line in lines:
        local_ref, local, _, remote = line.split()
        if set(local) == {"0"}:
            continue
        span = [local, "--not", "--remotes"] if set(remote) == {"0"} else [f"{remote}..{local}"]
        bad += scan_commits(git("rev-list", *span, cwd=cwd).split(), cwd, words)
    return bad


def scan_tree(words=None):
    words, bad = rules.private_words() if words is None else words, []
    for path in git("ls-files", "-z").split("\0"):
        f = rules.ROOT / path
        if not path or not f.is_file():
            continue
        bad += check_path(path)
        if f.stat().st_size > BIG:
            bad.append(f"{path}: larger than 5 MB")
            continue
        bad += check_text(path, f.read_text(encoding="utf-8", errors="replace"), words)
    return bad


def health():
    """Return [(name, ok, help)]."""
    from build import check
    hooks = subprocess.run(["git", "config", "core.hooksPath"], cwd=rules.ROOT, capture_output=True, text=True).stdout.strip()
    if hooks != ".githooks":
        git("config", "core.hooksPath", ".githooks")
        hooks = ".githooks"
    settings = json.loads((rules.ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
    text = json.dumps(settings.get("hooks") or {})
    private = ["config/profile.local.yaml", "workspace/x", ".runtime/x", ".env"]
    ignored = git("check-ignore", *private).split()
    tree, fits = scan_tree(), check.problems()
    return [
        ("Git checks each commit and push", hooks == ".githooks", "run this command again"),
        ("Claude Code asks the guard before each tool", "guard/hook.py" in text and "PreToolUse" in text, ".claude/settings.json has no guard"),
        ("Guard blocks a real test", blocks(), "tools/guard/hook.py does not answer"),
        ("Private folders are ignored by Git", len(ignored) == len(private), "check .gitignore"),
        ("No keys or private data in Git files", not tree, "; ".join(tree[:5])),
        ("Your private word list is filled", bool(rules.private_words()), "add private_words to config/profile.local.yaml"),
        ("Modules, roles and copies fit together", not fits, "; ".join(fits[:3])),
    ]


def blocks():
    call = {"hook_event_name": "PreToolUse", "tool_name": "Read", "tool_input": {"file_path": "C:/test/.ssh/id_rsa"}}
    r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("hook.py"))], input=json.dumps(call),
                       capture_output=True, text=True, encoding="utf-8", timeout=30)
    return '"deny"' in r.stdout


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    for name in ("staged", "push", "tree", "health"):
        g.add_argument("--" + name, action="store_true")
    g.add_argument("--range")
    a = p.parse_args(argv)
    if a.health:
        rows = health()
        for name, ok, fix in rows:
            print(f"{'ok  ' if ok else 'FIX '} {name}" + ("" if ok else f" -> {fix}"))
        print("Stop is ON. Agents may only read." if rules.STOP.exists() else "Stop is off.")
        return int(not all(ok for _, ok, _ in rows))
    try:
        bad = (scan_staged() if a.staged else scan_push(sys.stdin.read().splitlines()) if a.push
               else scan_tree() if a.tree else scan_commits(git("rev-list", a.range).split()))
    except (RuntimeError, ValueError) as e:
        bad = [f"The check could not run: {e}"]
    if bad:
        print("Stopped by the safety check:", *sorted(set(bad)), sep="\n  ", file=sys.stderr)
        return 1
    print("Safety check: clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
