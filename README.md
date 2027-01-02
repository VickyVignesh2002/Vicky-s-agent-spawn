# Vicky's Claude Code and Codex agents

Nineteen ready-made agent teams for personal life, work and research. There is no app to run. Open this folder in Claude Code or Codex and say what you want.

## Start

1. Install [Claude Code](https://code.claude.com/docs/en/overview) or [Codex](https://github.com/openai/codex), plus [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com/).
2. In this folder run `uv sync`, then `ollama pull bge-m3` and `ollama pull qwen3.5:2b`.
3. Run `hive inputs` (in PowerShell: `.\hive inputs`). It opens [input.html](input.html), where you add keys and answers.
4. Run `hive claude`, then type a request or a command such as `/hive-literature`.

**How to use it day to day:** see the [run book](RUNBOOK.md). **What each team does, with a block diagram:** open [USECASES.html](USECASES.html) in a browser.

## Choose the engine

| Command | Starts |
|---|---|
| `hive claude` | Claude Code with your subscription |
| `hive glm` | Claude Code with your GLM coding plan |
| `hive codex` | Codex with your ChatGPT sign-in |
| `hive codex-glm` | Codex with your GLM coding plan |
| `hive codex-local` | Codex with a local model |
| `hive status` | Shows which keys exist and how many GLM days are left |
| `hive langflow` | Langflow canvas at http://127.0.0.1:7860 |

GLM sessions use their own Claude folder in `.runtime/`, so your memory notes, connectors and personal plugins are not loaded there.

Inside a session, say "use nvidia for this", or type `/hive-model` for advice. From a phone or browser, run `/remote-control` in a Claude session and open [claude.ai/code](https://claude.ai/code).

## Modules

### Personal

| ID | Module | Command | Privacy |
|---|---|---|---|
| P1 | [AI dashboard](modules/personal/01-ai-dashboard/MODULE.md) | `/hive-dashboard` | private |
| P2 | [Finance and subscriptions](modules/personal/02-finance-subscriptions/MODULE.md) | `/hive-finance` | private |
| P3 | [Email assistant](modules/personal/03-email-assistant/MODULE.md) | `/hive-email` | private |
| P4 | [File organizer](modules/personal/04-file-organizer/MODULE.md) | `/hive-files` | private |
| P5 | [Morning digest](modules/personal/05-morning-digest/MODULE.md) | `/hive-digest` | private |
| P6 | [Content studio](modules/personal/06-content-studio/MODULE.md) | `/hive-content` | private |
| P7 | [Hiring](modules/personal/07-hiring/MODULE.md) | `/hive-jobs` | private |
| P8 | [Survey and interview](modules/personal/08-survey-interview/MODULE.md) | `/hive-interview` | private |
| P9 | [Stock research and paper trading](modules/personal/09-stock-research/MODULE.md) | `/hive-stocks` | private |

### Work

| ID | Module | Command | Privacy |
|---|---|---|---|
| W1 | [Meeting strategist](modules/work/01-meeting-strategist/MODULE.md) | `/hive-meeting` | work |
| W2 | [Lead researcher](modules/work/02-lead-researcher/MODULE.md) | `/hive-leads` | work |
| W3 | [Decision journal](modules/work/03-decision-journal/MODULE.md) | `/hive-decisions` | work |
| W4 | [Competitor watcher](modules/work/04-competitor-watcher/MODULE.md) | `/hive-competitors` | work |
| W5 | [Product to deployment](modules/work/05-product-to-deployment/MODULE.md) | `/hive-deploy` | work |
| W6 | [Work researcher](modules/work/06-work-researcher/MODULE.md) | `/hive-work-research` | work |

### Research

| ID | Module | Command | Privacy |
|---|---|---|---|
| R1 | [Literature review](modules/research/01-literature-review/MODULE.md) | `/hive-literature` | public |
| R2 | [Deep web research](modules/research/02-deep-web/MODULE.md) | `/hive-deep-web` | public |
| R3 | [Radar](modules/research/03-radar/MODULE.md) | `/hive-radar` | public |
| R4 | [Concept research](modules/research/04-concept-research/MODULE.md) | `/hive-concept` | private |

## Folders

```text
AGENTS.md               rules and module list, read by both engines
agents/shared/          worker and checker agents
agents/skills/          entry commands: hive, hive-model
agents/RUN.md           how every task runs
modules/<group>/<module>/
    MODULE.md           task list and team
    agents/             specialist roles
    tasks/              step-by-step recipes
    tools/              tools and their status
    skills/             open-source skills at a fixed version
    config.yaml         settings
config/                 models, memory sharing, your answers (not in Git)
tools/                  small helper scripts
workspace/              results and memory (not in Git)
.docs/                  design documents
```

## Safety

- Keys are kept in Windows Credential Manager, never in this repository.
- Sending, publishing, buying and deleting always wait for your approval.
- Free cloud models receive public data only.
- Stock work is research and paper trades. It is not financial advice.

## Licences

Skills under `modules/**/skills/` belong to their authors. Each folder keeps its licence and source version.
