# Hive: your personal, work and research agents

Status: **the agents are ready to use**. Date: 1 January 2027. These pages explain the design. To use the agents, start with the main [README](../README.md).

## What this is

Nineteen agent teams in one folder. Claude Code or Codex opens it and does the work, checks it, and asks you before anything is sent, spent or deleted. There is no separate app.

## Read these first

| Order | File | Why |
|---|---|---|
| 1 | [Vision and approaches](00-foundation/01-vision-and-approaches.md) | What I understood, the three options, and my recommendation |
| 2 | [Open questions](00-foundation/14-sources-and-open-questions.md) | The answers I need from you |
| 3 | [System architecture](00-foundation/02-system-architecture.md) | The whole picture |
| 4 | Any module `README.md` below | What that helper does for you |
| 5 | [Build roadmap](00-foundation/13-build-roadmap.md) | The order of work |

Each module has two files. `README.md` is in simple terms: what it covers, how it helps, what it needs and how to configure it. `architecture.md` has the agents, flow, sequence diagram, model pipeline, RAG and MCP connections.

## Modules

### Personal

| ID | Helper | In one line | Simple | Technical |
|---|---|---|---|---|
| P1 | AI dashboard | Your day, projects and AI usage on one page | [Read](10-personal/01-ai-dashboard/README.md) | [Architecture](10-personal/01-ai-dashboard/architecture.md) |
| P2 | Finance and subscriptions | Bills, savings, goals and which subscriptions are worth it | [Read](10-personal/02-finance-subscriptions/README.md) | [Architecture](10-personal/02-finance-subscriptions/architecture.md) |
| P3 | Email assistant | Sorts, summarises, drafts and reminds | [Read](10-personal/03-email-assistant/README.md) | [Architecture](10-personal/03-email-assistant/architecture.md) |
| P4 | File organizer | Cleans, names, finds duplicates and frees space | [Read](10-personal/04-file-organizer/README.md) | [Architecture](10-personal/04-file-organizer/architecture.md) |
| P5 | Morning digest | A short briefing to read, watch or hear | [Read](10-personal/05-morning-digest/README.md) | [Architecture](10-personal/05-morning-digest/architecture.md) |
| P6 | Content studio | From idea to published post or video | [Read](10-personal/06-content-studio/README.md) | [Architecture](10-personal/06-content-studio/architecture.md) |
| P7 | Hiring | Finds and prepares you for the right job | [Read](10-personal/07-hiring/README.md) | [Architecture](10-personal/07-hiring/architecture.md) |
| P8 | Survey and interview | Guides, transcript analysis and mock interviews | [Read](10-personal/08-survey-interview/README.md) | [Architecture](10-personal/08-survey-interview/architecture.md) |
| P9 | Stock research | Ideas, debate, risk limits and paper trades | [Read](10-personal/09-stock-research/README.md) | [Architecture](10-personal/09-stock-research/architecture.md) |

### Work

| ID | Helper | In one line | Simple | Technical |
|---|---|---|---|---|
| W1 | Meeting strategist | Prepares, logs and follows up | [Read](20-work/01-meeting-strategist/README.md) | [Architecture](20-work/01-meeting-strategist/architecture.md) |
| W2 | Lead researcher | Finds, checks and scores leads | [Read](20-work/02-lead-researcher/README.md) | [Architecture](20-work/02-lead-researcher/architecture.md) |
| W3 | Decision journal | Records decisions and learns from them | [Read](20-work/03-decision-journal/README.md) | [Architecture](20-work/03-decision-journal/architecture.md) |
| W4 | Competitor watcher | Tracks rivals and suggests replies | [Read](20-work/04-competitor-watcher/README.md) | [Architecture](20-work/04-competitor-watcher/architecture.md) |
| W5 | Product to deployment | Takes a ready product to the right buyer | [Read](20-work/05-product-to-deployment/README.md) | [Architecture](20-work/05-product-to-deployment/architecture.md) |
| W6 | Work researcher | Legal, finance, market and architecture research | [Read](20-work/06-work-researcher/README.md) | [Architecture](20-work/06-work-researcher/architecture.md) |

### Research

| ID | Helper | In one line | Simple | Technical |
|---|---|---|---|---|
| R1 | Literature review | Finds, screens and compares papers | [Read](30-research/01-literature-review/README.md) | [Architecture](30-research/01-literature-review/architecture.md) |
| R2 | Deep web research | Cross-checked reports with sources | [Read](30-research/02-deep-web/README.md) | [Architecture](30-research/02-deep-web/architecture.md) |
| R3 | Radar | Watches topics and reports only real changes | [Read](30-research/03-radar/README.md) | [Architecture](30-research/03-radar/architecture.md) |
| R4 | Concept research | Sends a team of experts at any idea | [Read](30-research/04-concept-research/README.md) | [Architecture](30-research/04-concept-research/architecture.md) |

## Foundation documents

| File | Covers |
|---|---|
| [01 Vision and approaches](00-foundation/01-vision-and-approaches.md) | Goals, options, recommendation |
| [02 System architecture](00-foundation/02-system-architecture.md) | Parts and how they connect |
| [03 Swarm orchestration](00-foundation/03-swarm-orchestration.md) | Agent teams, patterns, fallback |
| [04 Quality gate](00-foundation/04-quality-gate.md) | Validator, verifier, citation checker, critic |
| [05 Model pipeline](00-foundation/05-model-pipeline.md) | Claude, Codex, local and free models |
| [06 RAG architecture](00-foundation/06-rag-architecture.md) | Separate and shared memory |
| [07 Access](00-foundation/07-access-web-cli-phone.md) | Browser, Claude Code, Codex, phone |
| [08 Skills, MCP and tools](00-foundation/08-skills-mcp-tools-catalog.md) | What each module uses, with licences |
| [09 Configuration](00-foundation/09-config-guide.md) | How to change anything |
| [10 Security and approvals](00-foundation/10-security-privacy-approvals.md) | What runs alone and what asks you |
| [11 Cost and tokens](00-foundation/11-cost-and-tokens.md) | Staying inside your plan |
| [12 Portability, Git and backup](00-foundation/12-portability-git-backup.md) | Moving to another device |
| [13 Roadmap](00-foundation/13-build-roadmap.md) | Phases and checks |
| [15 Format and tool decisions](00-foundation/15-formats-and-tools-decisions.md) | HOCON, TOON, GLM, LangSmith, Langflow, Telegram Drive |
| [14 Sources and questions](00-foundation/14-sources-and-open-questions.md) | Evidence and what I need from you |

## Things that may surprise you

1. **Your laptop can run only small local models.** They are good for sorting and short summaries, not for deep reasoning.
2. **Background jobs use the same Claude limit as you do.** The design reserves a share for you.
3. **LinkedIn and Telegram restrict bots and AI.** Jobs, leads and digests use other sources.
4. **Stock research does not place orders.** It proposes, tests on paper, and you decide.
5. **Work data stays local** unless your local profile says your employer allows Claude.

## How to review

Open any file and write your comment under the heading it concerns, starting with `REVIEW:`. Or tell me in chat, for example "P5: no audio on weekends" or "drop W5". Diagrams appear when you open the files on GitHub, or in a VS Code preview that supports Mermaid.
