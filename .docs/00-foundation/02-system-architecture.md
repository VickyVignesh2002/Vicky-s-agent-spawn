# 02. System architecture

Status: **in place** since 1 January 2027. You changed Option C: there is no app and no background service. The folder holds agents, tasks and tools. Claude Code or Codex opens it and does the work.

## The big picture

```mermaid
flowchart TB
    YOU["You"] --> ENG
    subgraph ENG["Main engine, you choose"]
        E1["Claude Code, your subscription"]
        E2["Claude Code with your GLM plan"]
        E3["Codex"]
        E4["Codex with a local model"]
    end
    ENG --> RULES["AGENTS.md and RUN.md"]
    RULES --> SK["Entry skills: hive, hive-model and one for each module"]
    SK --> MOD["One module folder"]
    subgraph MOD2["Inside the module"]
        T["tasks"]
        R["agents: specialist roles"]
        TL["tools and skills"]
        CF["config.yaml"]
    end
    MOD --> MOD2
    MOD2 --> WK["Worker agents with limited tools"]
    WK --> GT["Checkers: validator, citations, verifier, critic"]
    GT --> OK{"Needs your approval?"}
    OK -->|"yes"| YOU
    OK -->|"no"| OUT[("workspace: results and memory")]
    WK --> SEL["Model selector for small jobs"]
    SEL --> L["Local model"]
    SEL --> FREE["NVIDIA, Groq, Gemini, OpenRouter: public data only"]
    KEYS["Windows Credential Manager"] -.-> SEL
```

## The parts

| Part | In simple words | Where |
|---|---|---|
| Rules | What every session must follow | `AGENTS.md`, `agents/RUN.md` |
| Entry skills | The commands you type, such as `/hive-literature` | `agents/skills/`, made from each `MODULE.md` |
| Workers | Six agent types with fixed tool limits | `agents/shared/` |
| Checkers | Four agent types that test results | `agents/shared/` |
| Specialist roles | 132 role files. A worker reads one and acts as that specialist. | `modules/*/*/agents/` |
| Tasks | 129 step-by-step recipes | `modules/*/*/tasks/` |
| Model selector | Sends small jobs to a local or free model | `config/models.yaml`, `tools/models/` |
| Memory | Separate for each module, shared by rule | `config/rag.yaml`, `tools/rag/` |
| Keys | Never in a file | Windows Credential Manager, filled by `input.html` |

## Why roles are files and not 132 registered agents

Claude Code loads the name and description of each registered agent in every session. Registering 132 would use up context before you ask anything. So only ten are registered: six workers and four checkers. Each worker gets one role file when it is needed.

This also makes safety clearer. Tool limits belong to the worker type. For example, anything that reads your mail has no tool that can send.

## Life of one request

```mermaid
sequenceDiagram
    actor You
    participant Main as Main session
    participant Mod as Module files
    participant Plan as hive-planner
    participant W as Workers
    participant G as Checkers

    You->>Main: Ask in plain words, or use a command
    Main->>Mod: Read MODULE.md, settings and one task
    Main->>Plan: Plan, when there are three steps or more
    Plan-->>Main: Steps, roles and check level
    Main->>W: Role file, inputs and limits, three at once at most
    W-->>Main: Results with sources
    Main->>G: Draft
    G-->>Main: Problems or pass
    Main-->>You: Result, and the exact action if one needs approval
    You->>Main: Yes, edit or no
    Main->>Main: Act, save to workspace, add to memory
```

## Folders

```text
AGENTS.md  CLAUDE.md  README.md  input.html  hive.cmd
agents/
  RUN.md                    how every task runs
  shared/                   6 workers and 4 checkers
  skills/                   hive, hive-model
modules/
  personal/01-ai-dashboard/ ... 09-stock-research/
  work/01-meeting-strategist/ ... 06-work-researcher/
  research/01-literature-review/ ... 04-concept-research/
      MODULE.md  config.yaml  agents/  tasks/  tools/  skills/
config/                     models.yaml, rag.yaml, profile.local.yaml (yours, not in Git)
tools/                      models, vault, rag, gate, files, launch, build, langflow, langsmith
.claude/  .codex/  .agents/ copies that the engines read, made by tools/build/sync.py
workspace/                  results and memory, not in Git
.runtime/                   Langflow, not in Git
```

## Limits to know about

- **Schedules:** nothing runs by itself. Use Claude Code's `/loop` or `/schedule`, or start a task yourself.
- **Codex limits:** Codex reads the same roles, but it does not enforce their tool limits. They are written as rules there.
- **Connectors:** Gmail, Calendar, Drive and NSE work in Claude sessions only.
- **Local models:** one small model at a time. The first answer after a break took about a minute in a test, and later ones were quick.
