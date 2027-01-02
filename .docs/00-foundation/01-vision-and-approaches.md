# 01. Vision and approaches

Status: **Option C approved on 1 January 2027, with one change from you: no new app.** The result is a folder of agents, tasks and tools that Claude Code or Codex opens. See [02](02-system-architecture.md). The comparison below is kept as the record of the decision.

"Hive" is a working name. It is used in the command names.

## What you asked for

One system on your laptop that runs 19 helpers in three groups:

| Group | Count | Modules |
|---|---|---|
| Personal | 9 | AI dashboard, finance and subscriptions, email, files, morning digest, content, hiring, survey and interview, stock research |
| Work | 6 | Meetings, leads, decisions, competitors, product to deployment, work research |
| Research | 4 | Literature, deep web, radar, concept research |

Your rules, as I understood them:

1. Every module is a team of agents with a planner, specialists, a validator, a verifier, a critic and a citation checker.
2. If Claude is unavailable or its limit is used up, local or free models take over.
3. Each module has its own RAG (searchable memory), and modules can share when allowed.
4. You can use it from a browser, Claude Code, Codex, or elsewhere, and choose the engine.
5. It lives on this laptop and can move to another device.
6. Git holds the history.
7. The only thing you pay for is your Claude subscription.

## What this means in plain words

You type or say what you want in one place. A small router works out which helper should handle it. That helper's team does the work, other agents check it, and you get a result with sources. Anything that sends, spends, deletes or publishes waits for your click.

## What I checked on this laptop (1 January 2027)

| Item | Found | What it means for the design |
|---|---|---|
| GPU | RTX 3050 Laptop, 4 GB VRAM | Only small local models run fast. One local model at a time. |
| RAM | 15.6 GB | Avoid many Docker services running together. |
| CPU | i5-12500H, 12 cores, 16 threads | Good enough for embeddings, reranking, speech and video rendering. |
| Free disk | C 59 GB, D 1286 GB, V 64 GB | Everything live stays on V. D is a USB drive, so it is for backups only. |
| Already installed | Git, GitHub CLI, Node 24, Python 3.13, uv, Docker, Ollama, FFmpeg, Claude Code 2.1.358 | Most of the base is ready. |
| Not installed | Codex CLI, rclone | Needed only for the Codex option and for cloud storage checks. |
| Ollama models | qwen3-vl:2b, phi3:mini, qwen2.5:3b-instruct, llama3.2:1b | Enough for a first version. Better choices are in [05](05-model-pipeline.md). |

## Three ways to build it

### Option A: Claude Code only

Every module is a set of Claude Code skills and subagents. You use it in the terminal, in VS Code, or through Claude's Remote Control in a browser.

- **Good:** least to build, and easy to maintain.
- **Bad:** no dashboard of your own, no real fallback when the Claude limit is reached, and scheduled work uses your Claude limit every time.

### Option B: a full custom platform

A separate web app and agent framework that uses models as plain APIs.

- **Good:** full control of screens and flows.
- **Bad:** the most to build and maintain. It also repeats things Claude Code already does well, such as file editing, tools, skills and permissions.

### Option C: a thin core with swappable engines (recommended)

A small local service called `hive-core` owns the schedule, jobs, memory, approvals and checks. It calls an engine to think: Claude Code, Codex, a local model, or a free cloud model. Claude Code and Codex can also call `hive-core` through MCP, so every entry point reaches the same modules.

- **Good:** your own browser console, a real fallback, and skills that work in both Claude Code and Codex. Most routine work costs no Claude tokens.
- **Bad:** there is one service to keep running, and we must keep it small.

### Comparison

| Question | A | B | C |
|---|---|---|---|
| Browser access with engine choice | Partly | Yes | Yes |
| Works when the Claude limit is reached | No | Yes | Yes |
| Separate and shared RAG | Weak | Yes | Yes |
| Amount to build | Small | Large | Medium |
| Moves to another device | Yes | Harder | Yes |
| Reuses open-source skills | Yes | No | Yes |

**My recommendation is C.** It is the only option that meets all seven of your rules without rebuilding what Claude Code already does.

## Not every module needs its own engine

Several of the 19 modules do similar work. Building 19 separate systems would be slow and costly to run, so the modules share four engines:

| Shared engine | What it does | Who uses it |
|---|---|---|
| Collector | Fetches feeds, pages, mail and files, and removes duplicates | P1, P3, P5, P6, P7, P9, W2, W4, R1, R3 |
| Researcher | Plans, searches, reads and writes cited reports | P7, P9, W1, W2, W5, W6, R1, R2, R4 |
| Gate | Validates, verifies, checks citations and critiques | All 19 |
| Publisher | Turns results into pages, audio, video, drafts and alerts | P1, P5, P6, W1, W4, R2, R3 |

Each module still has its own screen, settings, agents, memory and skills.

## Goals

- You spend less time on routine sorting, searching and reminding.
- Every claim in a report can be traced to a source.
- No paid service beyond your Claude subscription.
- You can move to a new laptop from a Git clone and one encrypted backup.

## Not goals

- A product for other people. See the subscription rule in [11](11-cost-and-tokens.md).
- Fully automatic sending, buying, applying or trading.
- Scraping sites that forbid it.

## What would make this a failure

- It sends or deletes something you did not approve.
- It uses up your Claude limit in the background, so you cannot do your own work.
- It gives confident answers with wrong or missing sources.
- It becomes so heavy that you stop using it.

## How I read unclear parts of your request

Please correct anything wrong here.

| You wrote | I read it as |
|---|---|
| "Lear researcher" (Work 6) | A work research desk for legal, finance, market, architecture and document questions. I named it **Work Researcher**. |
| "MoE model" | Two things: a mixture-of-experts **model** where one fits, and a mixture of expert **agents**. Both are in [05](05-model-pipeline.md). |
| "Hiering" | Job search for you, not hiring staff. |
| "Product status to deployment" | Check a product is ready, match it to the right leads, then help you contact and sell. |
| "telegram cloud connected with this lap" | You use Telegram as file storage. Telegram's terms limit AI use of its data, so the design is careful here. See [10](10-security-privacy-approvals.md). |
