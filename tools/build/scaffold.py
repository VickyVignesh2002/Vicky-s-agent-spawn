"""First-time setup of module folders from a spec. It never overwrites an existing module folder."""
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]


def bullets(items, mark="-"):
    return "\n".join(f"{i if mark == '1' else ''}{'. ' if mark == '1' else '- '}{x}" for i, x in enumerate(items, 1))


def main(folder):
    for f in sorted(pathlib.Path(folder).glob("*.yaml")):
        s = yaml.safe_load(f.read_text(encoding="utf-8"))
        d = ROOT / "modules" / s["group"] / s["slug"]
        if d.exists():
            print("exists, skipped:", d.relative_to(ROOT))
            continue
        for sub in ("agents", "tasks", "tools", "skills"):
            (d / sub).mkdir(parents=True)

        def put(path, text):
            (d / path).write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")

        doc = f"../../../.docs/{ {'personal': '10-personal', 'work': '20-work', 'research': '30-research'}[s['group']] }/{s['slug']}"
        team = "\n".join(f"| [{a['name']}](agents/{a['id']}.md) | `{a['worker']}` | {a['job']} |" for a in s["agents"])
        tasks = "\n".join(f"| [{t['name']}](tasks/{t['id']}.md) | \"{t['say']}\" | {t['approval']} |" for t in s["tasks"])
        head = yaml.safe_dump({k: s[k] for k in ("id", "name", "skill", "description", "privacy", "gate")},
                              sort_keys=False, allow_unicode=True, width=1000)
        put("MODULE.md", f"""---
{head}---

# {s['id'].upper()}. {s['name']}

{s['purpose']}

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple]({doc}/README.md), [technical]({doc}/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
{tasks}

## Team

| Role | Worker type | Job |
|---|---|---|
{team}

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `{s['gate']}`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/{s['id']}/`

## Needed from you

{bullets(s.get('blocked_by') or ['Nothing'])}
""")
        for a in s["agents"]:
            put(f"agents/{a['id']}.md", f"""# {a['name']}

Module: {s['id'].upper()} {s['name']}. Worker type: `{a['worker']}`.

{a['job']}

## Steps

{bullets(a['steps'], '1')}

## Return

{a['output']}

## Never

{bullets(a['never'])}
""")
        for t in s["tasks"]:
            put(f"tasks/{t['id']}.md", f"""# {t['name']}

Module: {s['id'].upper()} {s['name']}. Highest action level: `{t['approval']}`.

Say: "{t['say']}"

## Needs

{bullets(t['needs'] or ['Nothing'])}

## Steps

{bullets(t['steps'], '1')}

## Output

{t['output']}

## Done when

{bullets(t['done_when'])}
""")
        rows = "\n".join(f"| {x['name']} | {x['kind']} | {x['use']} | {x['status']} |" for x in s["tools"])
        put("tools/tools.md", f"# Tools for {s['id'].upper()} {s['name']}\n\n| Tool | Kind | Used for | Status |\n|---|---|---|---|\n{rows}\n")
        put("skills/wanted.txt", "\n".join(s["skills"]))
        put("config.yaml", f"# Settings for {s['id'].upper()} {s['name']}\n{s['config']}")
        print("made", d.relative_to(ROOT))


if __name__ == "__main__":
    main(sys.argv[1])
