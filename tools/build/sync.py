"""Copy the source files to the places Claude Code and Codex read.

  uv run python tools/build/sync.py          write the copies
  uv run python tools/build/sync.py --check  only report differences

Source: agents/shared, agents/skills and each MODULE.md. Do not edit the copies.
"""
import json
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]


def parts(path):
    _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
    return yaml.safe_load(head), body.strip()


def build():
    out = {}
    for f in sorted((ROOT / "agents" / "shared").glob("*.md")):
        meta, body = parts(f)
        out[f".claude/agents/hive/{f.name}"] = f.read_text(encoding="utf-8")
        limits = f"\n\nTool limits for this role (follow them, Codex does not enforce them): {meta['tools']}."
        text = json.dumps(body + limits, ensure_ascii=False)  # a JSON string is also a valid TOML string
        out[f".codex/agents/{f.stem}.toml"] = (f"name = {json.dumps(meta['name'])}\n"
                                               f"description = {json.dumps(meta['description'])}\n"
                                               f"developer_instructions = {text}\n")
    skills = {f.parent.name: f.read_text(encoding="utf-8") for f in (ROOT / "agents" / "skills").glob("*/SKILL.md")}
    for f in sorted((ROOT / "modules").glob("*/*/MODULE.md")):
        meta, _ = parts(f)
        rel = f.parent.relative_to(ROOT).as_posix()
        skills[meta["skill"]] = (f"---\nname: {meta['skill']}\ndescription: {json.dumps(meta['description'], ensure_ascii=False)}\n---\n\n"
                                 f"# {meta['name']}\n\nRequest: $ARGUMENTS\n\n"
                                 f"1. Read `{rel}/MODULE.md` and choose the task that fits. If the request is empty, show the task table.\n"
                                 f"2. Follow `agents/RUN.md`.\n")
    for name, text in skills.items():
        out[f".claude/skills/{name}/SKILL.md"] = text
        out[f".agents/skills/{name}/SKILL.md"] = text
    return out


def main():
    check, wrong = "--check" in sys.argv, []
    want = build()
    for rel, text in want.items():
        p = ROOT / rel
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            wrong.append(rel)
            if not check:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(want)} files, {len(wrong)} {'out of date' if check else 'written'}")
    return 1 if check and wrong else 0


if __name__ == "__main__":
    sys.exit(main())
