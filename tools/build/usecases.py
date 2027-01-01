"""Build USECASES.html: what each module does, what it uses, and its block diagram.

Tasks, tools, models, memory and status come from the module files and RUNBOOK.md.
Only the diagrams below are written by hand. Run: uv run python tools/build/usecases.py
"""
import html
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from build import sync  # noqa: E402

PAGE = ROOT / "USECASES.html"

# id | task file | inputs | steps | outputs
# Steps run from top to bottom. "&" joins steps that run side by side. "role: what it does".
# Roles are file names in the module's agents folder, plus main (your session), you, and gate (only when
# the checks run before the last step).
FLOWS = """
p1|daily-overview|Project list; Newest digest from P5; Open approvals|project-tracker: updates the state of each project; main: collects approvals and unfinished tasks; dashboard-builder: rebuilds the page|Dashboard page; The three things that matter most
p2|subscription-audit|Statements you exported (CSV or PDF), at least 3 months|subscription-detective: finds repeat payments; you: confirm which ones you still use; fit-analyst: suggests keep, change or cancel|Subscription list with one monthly cost; Cancel steps, which you do yourself
p3|daily-mail-brief|Unread mail; Threads from important people|mail-fetcher: collects the threads; thread-summarizer: shortens each one that needs an answer; follow-up-tracker: adds late replies and promises|One-page brief; Small facts for P2, P5 and P7
p4|clean-downloads|Files in the folder you allow|scanner: lists files and flags risky ones; content-reader: reads files no rule covers & image-sorter: groups the images; plan-builder: makes names, folders and reasons; gate: here, before you see the plan; you: approve the plan or a part of it; main: moves the files with the tidy script|Tidy folder; Undo journal; Short result
p5|morning-brief|Your topics; Calendar; Mail facts from P3; Changes from R3|news-scout: searches up to three topics at once; day-planner: prepares meetings and mail; change-reporter: adds changes and follow-ups; teacher: writes one idea to learn; editor: picks the top three|Digest page, with a link and date for each news item
p6|write-piece|Your topic; Your own experience; Writing samples|editor-in-chief: writes the brief; you: confirm the message and audience; content-researcher: builds the fact sheet; outliner: writes the outline; draft-writer: writes and edits the draft; seo-and-comments: checks titles and links|Draft; Table of claims and sources
p7|find-jobs|Job titles, countries and minimum pay; Your confirmed skills; Public job pages|job-collector: collects openings and dates; fit-scorer: scores each job by code; company-checker: checks the top ten companies; gate: here; main: adds expected pay, with its source|Job table to compare; Shortlist file
p8|analyse-transcripts|Interview transcripts; Consent of each person|transcript-cleaner: checks consent and hides personal details; coder: labels as coder A & coder: labels again as coder B; theme-builder: measures agreement and builds themes|Findings with exact quotes; Table of labels
p9|company-study|Company symbol; Filings; Past prices|data-keeper: checks the data; filings-reader: takes facts from filings; event-and-alt-data-analyst: adds events and signals; persona-debater: argues for and against; risk-officer: runs the limit check; main: chooses study, wait or avoid|Study with both sides and sources; No real order, ever
w1|prepare-meeting|Meeting title, time and people; Your goal; Past notes|people-researcher: finds public facts on the company; history-finder: finds old decisions and open actions; meeting-strategist: writes goal, fallback and questions; agenda-writer: makes a timed agenda|One-page meeting brief
w2|build-lead-list|Your ideal customer; Public company pages|icp-planner: writes the search plan; source-gatherer: collects facts, up to three at once; lead-scorer: removes duplicates and scores by code; gate: here; lead-strategist: picks the first five to call|Lead table with scores and reasons; Lead report
w3|record-decision|Your choice; The reason; How sure you are, in percent|main: asks for missing fields; record-keeper: drafts it and finds related records; bias-auditor: questions a choice that is hard to undo; gate: here, before you confirm; you: confirm the final record|Decision record; Review date
w4|check-changes|List of rival pages; Last saved copies|page-collector: reads the listed pages; change-analyst: compares and removes noise; page-collector: opens changed price pages again; market-analyst: explains what changed; gate: here; response-advisor: suggests up to two answers, or none|Change list, before and after; Change table
w5|check-readiness|Product entry; GitHub releases, issues and tests|status-collector: collects facts and applies the rules; feature-mapper: groups features and lists claims you must not make|Ready, pilot only or not ready; Feature list with proof
w6|legal-question|Your question; Country; Your situation in general words|research-planner: sets area, country and risk; legal-researcher: finds the official text and the gaps; report-writer: writes the answer|Answer with official links; Questions for a professional
r1|full-review|Research question; Years and limits|protocol-planner: writes the search rules; you: accept or change them; paper-finder: collects papers; screener: first reading & screener: second, separate reading; record-keeper: compares both and saves open copies; extractor: fills one table row per paper; retraction-checker: looks for withdrawn papers; method-comparer: compares the methods; gap-finder: tests possible gaps|Review; Paper table and evidence matrix; Reference list
r2|cited-answer|Your question; Depth: quick, normal or deep|research-planner: splits it into smaller questions; web-researcher: searches, up to three at once; source-keeper: saves claims and sources; independence-checker: groups sources that copy each other; cross-checker: tests the key claims; research-planner: starts another round if needed; report-writer: writes the memo|Report, each claim with a source; Table of claims and sources
r3|run-checks|Your watch list; Last saved copies|snapshot-keeper: checks the due pages; source-scout: runs the due searches; change-explainer: groups and scores changes; second-look: confirms urgent ones; briefing-writer: writes the list|Change list, urgent first; Notes for P5, W4, P9 and R4
r4|full-study|Your idea; Country and goal|expert-gate: frames the idea and picks experts; you: confirm the question and experts; legal-expert: law & financial-expert: money & technical-expert: technology & optional-expert: others, if the idea needs them; model-builder: calculates the numbers; debater: argues for, then against; memo-writer: judges both sides; gate: here, before you decide; you: choose go, no-go or test first|Decision memo; Each expert's layer; Numbers and evidence
"""

GROUPS = [("personal", "Personal", "Your day, mail, files, money and career."),
          ("work", "Work", "Meetings, leads, decisions and products. Client text stays with local models until you allow more."),
          ("research", "Research", "Papers, the web, things to watch and new ideas.")]
MODEL = {"haiku": "Haiku", "sonnet": "Sonnet", "opus": "Opus"}
CHECKS = {"G0": [("Form check", "numbers, dates and format", "Haiku or script")]}
CHECKS["G1"] = CHECKS["G0"] + [("Short critique", "looks for weak points", "local model")]
CHECKS["G2"] = [("Form check", "numbers, dates and format", "Haiku"), ("Link check", "links open, quotes exist", "script + Haiku"),
                ("Claim check", "the source says it", "Haiku"), ("Critic", "argues against it", "Opus")]
CHECKS["G3"] = CHECKS["G2"] + [("Second critic", "another model, if allowed", "other model"), ("You", "approve the result", "")]
PRIVACY = {"private": "Private. Free cloud helpers never get this text.",
           "work": "Work. Client files go to local models only, until you allow more.",
           "public": "Public. Free cloud helpers may be used."}
LEVEL = {"A0": "only reads", "A1": "can be undone", "A2": "asks you first: reaches people", "A3": "asks you first: costs money or deletes"}
ARROW = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M2 12h18M14 6l6 6-6 6" fill="none" '
         'stroke="currentColor" stroke-width="2"/></svg>')
BOTH = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 2v20M6 8l6-6 6 6M6 16l6 6 6-6" fill="none" '
        'stroke="currentColor" stroke-width="2"/></svg>')
E = html.escape


def rows(text):
    """Cells of each Markdown table row, without the two header rows."""
    lines = [x for x in text.splitlines() if x.startswith("|")]
    return [[re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", c).replace("`", "").strip() for c in x.strip("|").split("|")] for x in lines[2:]]


def section(text, name):
    found = re.search(rf"(?ms)^#+ {name}\n(.*?)(?=^#+ |\Z)", text)
    return found[1] if found else ""


def load():
    """Everything the page needs, one entry for each module."""
    flows = {x.split("|")[0]: x.split("|")[1:] for x in FLOWS.strip().splitlines()}
    status = {r[0].split()[0].lower(): r for r in rows(section((ROOT / "RUNBOOK.md").read_text(encoding="utf-8"), "Modules"))}
    rag = yaml.safe_load((ROOT / "config" / "rag.yaml").read_text(encoding="utf-8"))["collections"]
    worker = {f.stem: MODEL[sync.parts(f)[0]["model"]] for f in (ROOT / "agents" / "shared").glob("*.md")}
    out = []
    for f in sorted((ROOT / "modules").glob("*/*/MODULE.md")):
        meta, body = sync.parts(f)
        task, inputs, steps, results = flows[meta["id"]]
        text = (f.parent / "tasks" / f"{task}.md").read_text(encoding="utf-8")
        roles = {"main": ("Your session", "the model you chose"), "you": ("You", ""), "gate": ("Checks run", "")}
        for a in (f.parent / "agents").glob("*.md"):
            t = a.read_text(encoding="utf-8")
            kind = re.search(r"Worker type: `([^`]+)`", t)[1]
            roles[a.stem] = (re.search(r"(?m)^# (.+)", t)[1], worker[kind] + (" + scripts" if kind == "hive-worker" else ""))
        flow = [[[x.strip() for x in s.split(":", 1)] for s in step.split("&")] for step in steps.split(";")]
        out.append(dict(
            meta, group=f.parts[-3], command="/" + meta["skill"], intro=re.search(r"(?m)^# .+\n+(.+)", body)[1],
            tasks=rows(section(body, "Tasks")), tools=rows((f.parent / "tools" / "tools.md").read_text(encoding="utf-8")),
            flow=[[(*roles[r], does) for r, does in step] for step in flow], used={r for step in flow for r, _ in step},
            steps=set(re.findall(r"(?m)^\d+\. ([a-z0-9-]+):", section(text, "Steps"))),
            inputs=[x.strip() for x in inputs.split(";")], results=[x.strip() for x in results.split(";")],
            title=re.search(r"(?m)^# (.+)", text)[1], say=re.search(r'Say: "(.+)"', text)[1], check=re.search(r"\bgate: .*?(G[0-3])", text)[1],
            readers=[r.upper() for r in rag[meta["id"]]["readers"]], ready=status[meta["id"]][2], tested=status[meta["id"]][3]))
    return out


def items(values):
    return "<ul>" + "".join(f"<li>{E(v)}</li>" for v in values) + "</ul>"


def box(name, does, model=""):
    mark = {"You": " you", "Checks run": " gate"}.get(name, "")
    return f'<div class="box{mark}"><b>{E(name)}</b><span>{E(does)}</span>{f"<i>{E(model)}</i>" if model else ""}</div>'


def diagram(m):
    steps = "".join(f'<li class="n{len(s)}">' + "".join(box(n, d, k) for n, k, d in s) + "</li>" for s in m["flow"])
    helpers = "local Qwen" + (", Groq, NVIDIA, Gemini or OpenRouter" if m["privacy"] == "public" else " only")
    names = {k.split(" +")[0] for s in m["flow"] for _, k, _ in s}
    team = [x for x in MODEL.values() if x in names]
    shared = f'Also read by {", ".join(m["readers"])}' if m["readers"] else "No other module reads it"
    label = f'{m["name"]}: {", ".join(m["inputs"])} go through {len(m["flow"])} steps and the checks, and become {", ".join(m["results"])}'
    return f"""<figure><div class="dia" role="group" aria-label="{E(label)}">
<div class="in"><h4>Input</h4>{items(m["inputs"])}</div><div class="arr">{ARROW}<span>read by</span></div>
<div><h4>Process</h4><ol>{steps}</ol>
<div class="both">{BOTH}<span>asks, reads and saves</span></div>
<div class="base"><div><h4>Model</h4><p>{E(" and ".join(team))} for the team. Small jobs: {E(helpers)}.</p></div>
<div><h4>Data and memory</h4><p>Files in workspace/{m["id"]}. Memory {m["id"].upper()} on this laptop. {E(shared)}.</p></div></div></div>
<div class="arr two-way">{BOTH}<span>draft, fixes</span></div><div class="chk"><h4>Checks, {m["check"]}</h4>{"".join(box(*c) for c in CHECKS[m["check"]])}</div>
<div class="arr">{ARROW}<span>passed</span></div><div class="out"><h4>Output</h4>{items(m["results"])}</div></div>
<figcaption>Task shown: {E(m["title"])}. You say: “{E(m["say"])}”</figcaption></figure>"""


def module(m):
    ready = [t for t in m["tools"] if re.match(r"ready|gh is ready|runs on|made on|created", t[3])]
    login = [t for t in m["tools"] if t[3].startswith("needs")]
    later = [t for t in m["tools"] if t[3].startswith("not installed")]
    used = "".join(f"<li><b>{E(t[0])}</b> {E(t[2])}</li>" for t in ready)
    more = (f'<p class="later"><b>Needs your sign-in or key:</b> {E(", ".join(t[0] for t in login))}</p>' if login else "") + (
        f'<p class="later"><b>Not installed:</b> {E(", ".join(t[0] for t in later))}</p>' if later else "")
    tasks = "".join(f'<li><b>{E(t[0])}</b> “{E(t[1].strip(chr(34)))}” <small>{LEVEL[t[2]]}</small></li>' for t in m["tasks"])
    return f"""<section class="mod" id="{m["id"]}"><h3><span>{m["id"].upper()}</span> {E(m["name"])}</h3>
<div class="two"><p class="lead">{E(m["intro"])}</p><dl><dt>Start with</dt><dd><code>{m["command"]}</code></dd><dt>Ready?</dt><dd>{E(m["ready"])}</dd>
<dt>Tried for real</dt><dd>{E(m["tested"])}</dd><dt>Privacy</dt><dd>{PRIVACY[m["privacy"]]}</dd></dl></div>
{diagram(m)}
<div class="two even"><div><h4>What you can ask</h4><ul class="plain">{tasks}</ul></div><div><h4>What it uses</h4><ul class="plain">{used}</ul>{more}</div></div>
<p class="up"><a href="#list">Back to the list</a></p></section>"""


CSS = """:root{color-scheme:light dark;--bg:light-dark(#fff,#10191e);--ink:light-dark(#121212,#eef3f5);--soft:light-dark(#4c585e,#a9b8bf);--line:light-dark(#c9d5da,#31434c);--pale:light-dark(#e3ecf0,#1b2a32);--slate:light-dark(#2e6f8e,#7fc0de);--red:light-dark(#e3120b,#ff6a5f)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-wrap:break-word}
.wrap{max-width:1240px;margin:auto;padding:0 20px 48px}
h1,h2,h3{font-family:"Source Serif 4",Georgia,serif;font-weight:600;line-height:1.12;margin:0;text-wrap:balance}
h1{font-size:clamp(34px,5vw,54px);max-width:17ch}h1::before{content:"";display:block;width:56px;height:18px;background:var(--red);margin-bottom:28px}
h2{font-size:clamp(28px,3.4vw,38px);border-top:4px solid var(--ink);padding-top:14px;margin-top:64px}h2+p{margin:8px 0 0;color:var(--soft);max-width:62ch}
h3{font-size:27px}h3 span{color:var(--red)}h4{font-size:15px;margin:0 0 8px}
.top{max-width:64ch;font-size:18px;margin:16px 0 0}p{margin:0}a{color:inherit;text-decoration-color:var(--red);text-decoration-thickness:2px;text-underline-offset:3px}
:focus-visible{outline:3px solid var(--slate);outline-offset:2px}
.idx{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:20px}.idx ul{list-style:none;margin:0;padding:0}.idx a{display:flex;align-items:center;min-height:44px;gap:10px;text-decoration:none;border-bottom:1px solid var(--line);padding:6px 0}.idx a:hover{color:var(--red)}.idx b{min-width:28px}.idx small{margin-inline-start:auto;text-align:end;white-space:nowrap}
small{font-size:13px;color:var(--soft)}
.mod{border-top:1px solid var(--ink);padding-top:22px;margin-top:40px;scroll-margin-top:8px}
.two{display:grid;grid-template-columns:3fr 2fr;gap:16px 40px;margin-top:10px}.even{grid-template-columns:1fr 1fr;margin-top:22px}.lead{font-size:18px;max-width:60ch}
dl{display:grid;grid-template-columns:8em 1fr;gap:5px 12px;margin:0;font-size:15px;align-content:start}dt{color:var(--soft)}dd{margin:0}code{font:14px ui-monospace,Consolas,monospace}
.plain{list-style:none;padding:0;margin:0;font-size:15px}.plain li{padding:7px 0;border-top:1px solid var(--line)}.plain b,.plain small{display:block}.later{font-size:15px;border-top:1px solid var(--line);padding-top:7px}.later+.later{margin-top:7px}
.up{margin-top:14px;font-size:15px}.up a{display:inline-flex;min-height:44px;align-items:center}
figure{margin:22px 0 0}figcaption{font-size:14px;color:var(--soft);margin-top:10px}
.dia{display:grid;grid-template-columns:minmax(0,1fr) 54px minmax(0,2.5fr) 54px minmax(0,1.15fr) 54px minmax(0,1fr);background:var(--pale);padding:20px 16px;align-items:start;font-size:14px;line-height:1.4}
.arr{display:flex;flex-direction:column;align-items:center;gap:2px;padding-top:34px;color:var(--slate);font-size:13px;text-align:center}.arr span,.both span{color:var(--ink)}
.dia ul{margin:0;padding:0;list-style:none}.in li,.out li{background:var(--bg);border:1px solid var(--slate);padding:9px 10px;margin-bottom:8px}.out li{border-width:2px}
.dia ol{list-style:none;margin:0;padding:0}.dia ol>li{display:grid;gap:8px;position:relative;padding-bottom:20px}.dia ol>li:not(:last-child)::after{content:"↓";position:absolute;bottom:0;inset-inline:0;text-align:center;line-height:20px;color:var(--slate);font-weight:600}.dia ol>li:last-child{padding-bottom:0}.n2,.n4{grid-template-columns:1fr 1fr}.n3{grid-template-columns:1fr 1fr 1fr}
.box{background:var(--bg);border:1px solid var(--line);padding:8px 10px}.box b,.box span,.box i{display:block}.box i{font-style:normal;font-size:13px;color:var(--slate)}.box.you{border:2px solid var(--red)}.box.gate{background:none;border:1px solid var(--slate)}.two-way svg{transform:rotate(90deg)}.chk .box{margin-bottom:8px}
.both{display:flex;align-items:center;justify-content:center;gap:6px;color:var(--slate);font-size:13px;margin:8px 0}.base{display:grid;grid-template-columns:1fr 1fr;gap:8px}.base>div{border:1px dashed var(--slate);padding:10px}
.legend{display:flex;flex-wrap:wrap;gap:8px 24px;margin-top:14px;font-size:15px}.legend span::before{content:"";display:inline-block;width:16px;height:12px;border:2px solid var(--red);margin-inline-end:7px;background:var(--bg)}.legend .m::before{border:1px dashed var(--slate)}.legend .o::before{border:2px solid var(--slate)}
.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:20px 32px;margin-top:18px}.rules>div{border-top:1px solid var(--ink);padding-top:10px}
@media(max-width:940px){.dia{grid-template-columns:1fr}.arr{flex-direction:row;justify-content:center;padding:6px 0 10px}.arr svg{transform:rotate(90deg)}.two-way svg{transform:none}.idx,.two,.even,.rules{grid-template-columns:1fr}}
@media(max-width:520px){.wrap{padding:0 16px 40px}.dia{padding:16px 12px}.n3,.base{grid-template-columns:1fr}dl{grid-template-columns:7em 1fr}}"""


def build():
    mods = load()
    index = "".join(f'<div><h4>{name}</h4><ul>' + "".join(
        f'<li><a href="#{m["id"]}"><b>{m["id"].upper()}</b>{E(m["name"])}<small>{"Tried" if m["tested"] != "Not yet" else "Not tried"}</small></a></li>'
        for m in mods if m["group"] == g) + "</ul></div>" for g, name, _ in GROUPS)
    body = "".join(f"<h2>{name}</h2><p>{text}</p>" + "".join(module(m) for m in mods if m["group"] == g) for g, name, text in GROUPS)
    tried = sum(m["tested"] != "Not yet" for m in mods)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Hive use cases</title>
<meta name="claude:search" content="Guide to the {len(mods)} Hive agent teams for personal, work and research jobs. Each use case shows what it does, what you can ask, the tools and models it uses, and its own block diagram from input through process, model and memory to checks and output. Also known as the agent catalogue, architecture diagrams or module overview.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&amp;family=Source+Serif+4:wght@600&amp;display=swap">
<style>{CSS}</style></head><body><div class="wrap">
<header><h1>{len(mods)} agent teams and how each one works</h1>
<p class="top">You say what you want in Claude Code or Codex. One team does the work, other agents check it, and you decide before anything reaches a person, costs money or deletes. {tried} of the {len(mods)} teams have been tried with real data so far.</p></header>
<h2 id="list">Choose a use case</h2><div class="idx">{index}</div>
<h2>How to read the diagrams</h2><p>Each diagram follows one main task from input to output. The blue text in a box names the model in Claude Code. In Codex, the same roles use Codex models.</p>
<div class="legend"><span>You decide here</span><span class="m">Model and memory behind the steps</span><span class="o">Result you get</span></div>
<div class="rules"><div><h4>Checks grow with the risk</h4><p>G0 checks form and numbers. G1 adds a short critique. G2 checks links, claims and logic. G3 adds a second critic and your approval.</p></div>
<div><h4>A guard in code</h4><p>It looks for keys, private files and dangerous commands before a tool runs in Claude Code, and again before Git saves or sends. It lowers the risk, but it does not catch everything.</p></div>
<div><h4>Nothing runs alone</h4><p>Agents exist only while a task runs. Results are files in the workspace folder, which Git does not upload.</p></div></div>
{body}</div></body></html>
"""


if __name__ == "__main__":
    PAGE.write_text(build(), encoding="utf-8", newline="\n")
    print(f"Wrote {PAGE.name}")
