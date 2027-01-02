"""Copy the chosen open-source skills into each module, at one fixed version.

They sit in modules/<group>/<module>/skills/. They are read only when a task needs them, so they cost no context.
  uv run python tools/build/vendor_skills.py <folder with repository downloads>
Repositories are listed in tools/build/skill_sources.json.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SOURCES = json.loads(pathlib.Path(__file__).with_name("skill_sources.json").read_text(encoding="utf-8"))
RISKY = {
    "runs a download": r"(?:curl|wget|iwr|irm)\b[^\n|]*\|\s*(?:sh|bash|python|iex)",
    "hidden code": r"(?:base64\s+-d|b64decode|FromBase64String|\beval\(|\bexec\()",
    "deletes files": r"rm\s+-rf\s+[~/$]|Remove-Item[^\n]*-Recurse|shutil\.rmtree",
    "reads secrets": r"\.ssh/|\.aws/credentials|id_rsa|\.netrc|Credential Manager",
    "skips approval": r"dangerously-skip-permissions|bypassPermissions|ignore (?:all )?previous instructions",
    "hidden characters": "[\u200b\u202a-\u202e\u2060-\u2064\U000e0000-\U000e007f]",
}


def find(base, name):
    want = name.split("/")
    hits = [p.parent for p in base.rglob("SKILL.md") if p.parent.name == want[-1]
            and (len(want) == 1 or want[0] in p.relative_to(base).parts)
            and not {"tests", "evals"} & set(p.relative_to(base).parts)]
    return min(hits, key=lambda p: (any(x.startswith(".") for x in p.relative_to(base).parts), len(p.parts), str(p))) if hits else None


def scan(folder):
    notes = []
    for f in folder.rglob("*"):
        if f.is_symlink():
            notes.append((f.name, "link"))
        elif f.is_file():
            text = f.read_bytes().decode("utf-8", "ignore")
            notes += [(f.relative_to(folder).as_posix(), why) for why, rx in RISKY.items() if re.search(rx, text, re.I)]
    return notes


def main(downloads):
    downloads, report = pathlib.Path(downloads), []
    for wanted in sorted((ROOT / "modules").glob("*/*/skills/wanted.txt")):
        rows = []
        for line in wanted.read_text(encoding="utf-8").split("\n"):
            src, _, name = (x.strip() for x in line.partition(":"))
            if not name:
                continue
            s = SOURCES.get(src)
            if not s:
                rows.append(f"| {name} | Already on this laptop | - | Installed for Claude Code only |")
                continue
            if not s["copy"]:
                rows.append(f"| {name} | [{s['repo']}](https://github.com/{s['repo']}) | {s['licence']} | Not copied. {s['why']} |")
                continue
            folder = find(downloads / src, name)
            if not folder:
                report.append((src, name, "NOT FOUND"))
                continue
            found = scan(folder)
            if found:
                report += [(src, name, f"{f}: {w}") for f, w in found]
            blocked = f"{src}/{name}" in s.get("blocked", [])
            target = wanted.parent / f"{src}-{folder.name}"
            if not blocked:
                shutil.copytree(folder, target, dirs_exist_ok=True,
                                ignore=shutil.ignore_patterns("*.pyc", "__pycache__", ".git", "node_modules"))
                shutil.copy2(downloads / src / s["licence_file"], target / "LICENSE-SOURCE.txt")
            state = "Left out after the scan" if blocked else f"[{target.name}]({target.name}/SKILL.md)"
            rows.append(f"| {name} | [{s['repo']}](https://github.com/{s['repo']}/tree/{s['commit']}) | {s['licence']} | {state} |")
        (wanted.parent / "README.md").write_text(
            "# Open-source skills for this module\n\nRead one only when a task needs its method. Where it disagrees with "
            "`agents/RUN.md`, follow `RUN.md`.\n\n| Skill | Source | Licence | Where |\n|---|---|---|---|\n" + "\n".join(rows) + "\n",
            encoding="utf-8", newline="\n")
    # Our own security fixes go on top of the original files.
    subprocess.run(["git", "apply", "--ignore-whitespace", str(pathlib.Path(__file__).with_name("skill_fixes.patch"))], cwd=ROOT, check=True)
    for r in report:
        print(" | ".join(r))
    print(len(report), "scan notes")


if __name__ == "__main__":
    main(sys.argv[1])
