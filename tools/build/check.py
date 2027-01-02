"""Check that every module, role, task and setting fits together."""
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build import sync  # noqa: E402

WORKERS = {f.stem for f in (ROOT / "agents" / "shared").glob("*.md")}
CHECKERS = {"hive-validator", "hive-citation-checker", "hive-verifier", "hive-critic"}


def problems():
    bad, seen = [], set()
    rag = yaml.safe_load((ROOT / "config" / "rag.yaml").read_text(encoding="utf-8"))["collections"]
    models = yaml.safe_load((ROOT / "config" / "models.yaml").read_text(encoding="utf-8"))
    for name, t in models["tasks"].items():
        bad += [f"models.yaml: {name} names unknown provider {p}" for p in t["order"] if p not in models["providers"]]
    for name, c in rag.items():
        bad += [f"rag.yaml: {name} has unknown reader {r}" for r in c["readers"] if r != "*" and r not in rag]
    for f in sorted((ROOT / "modules").glob("*/*/MODULE.md")):
        d, (meta, body) = f.parent, sync.parts(f)
        where = d.relative_to(ROOT).as_posix()
        for key in ("id", "skill"):
            if meta[key] in seen:
                bad.append(f"{where}: {key} {meta[key]} is used twice")
            seen.add(meta[key])
        if meta["id"] not in rag:
            bad.append(f"{where}: no memory collection")
        elif rag[meta["id"]]["privacy"] != meta["privacy"]:
            bad.append(f"{where}: privacy differs from rag.yaml")
        if len(meta["description"]) > 200 or not meta["description"].startswith("Use when"):
            bad.append(f"{where}: description should start with 'Use when' and stay under 200 characters")
        if not isinstance(yaml.safe_load((d / "config.yaml").read_text(encoding="utf-8")), dict):
            bad.append(f"{where}: config.yaml is empty")
        roles = {a.stem for a in (d / "agents").glob("*.md")}
        for a in (d / "agents").glob("*.md"):
            m = re.search(r"Worker type: `([^`]+)`", a.read_text(encoding="utf-8"))
            if not m or m[1] not in WORKERS - CHECKERS:
                bad.append(f"{where}/agents/{a.name}: unknown worker type")
        for t in (d / "tasks").glob("*.md"):
            text = t.read_text(encoding="utf-8")
            steps = re.findall(r"(?m)^\d+\. ([a-z0-9-]+):", text.split("## Steps")[1].split("## Output")[0])
            bad += [f"{where}/tasks/{t.name}: unknown role {s}" for s in steps if s not in roles | {"main", "gate", "you"}]
            if not steps:
                bad.append(f"{where}/tasks/{t.name}: no steps")
            level = re.search(r"Highest action level: `(A[0-3])`", text)
            if not level:
                bad.append(f"{where}/tasks/{t.name}: no action level")
            elif level[1] in ("A2", "A3") and not re.search(r"(?m)^\d+\. you:", text):
                bad.append(f"{where}/tasks/{t.name}: {level[1]} without a step where you approve")
        for g in (f, *(d / "agents").glob("*.md"), *(d / "tasks").glob("*.md"), *(d / "tools").glob("*.md")):
            for link in re.findall(r"\]\((?!https?:|#)([^)#\s]+)", g.read_text(encoding="utf-8")):
                if not (g.parent / link).exists():
                    bad.append(f"{g.relative_to(ROOT).as_posix()}: broken link {link}")
            for script in re.findall(r"\btools/(?:models|rag|gate|files|vault|launch|work)/\w+\.py", g.read_text(encoding="utf-8")):
                if not (ROOT / script).exists():
                    bad.append(f"{g.relative_to(ROOT).as_posix()}: missing script {script}")
    for rel, text in sync.build().items():
        p = ROOT / rel
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            bad.append(f"{rel}: out of date, run tools/build/sync.py")
    return bad


if __name__ == "__main__":
    found = problems()
    print("\n".join(found) or "All modules fit together.")
    sys.exit(bool(found))
