# 03. Swarm orchestration

Status: in place. Claude Code or Codex runs the team by following `agents/RUN.md`. Parts about `hive-core`, job states and `swarm.yaml` describe the older service idea and are not used. This explains how every agent team works. The 19 module files only describe what is different.

## The team shape

```mermaid
flowchart LR
    REQ["Request"] --> PL["Planner"]
    PL --> S1["Specialist 1"]
    PL --> S2["Specialist 2"]
    PL --> S3["Specialist 3"]
    S1 --> SY["Synthesizer"]
    S2 --> SY
    S3 --> SY
    SY --> VA["Validator"]
    VA --> VE["Verifier"]
    VE --> CI["Citation checker"]
    CI --> CR["Critic"]
    CR -->|"problems"| PL
    CR -->|"passed"| AP["Approval or result"]
```

## Roles

| Role | Job | Usual engine |
|---|---|---|
| Planner | Breaks the request into small tasks with a budget | Claude Sonnet, or a local model for known recipes |
| Specialist | Does one narrow task, such as "read these filings" | Depends on the task |
| Synthesizer | Combines the results and shows disagreements | Claude Sonnet |
| Validator | Checks format, numbers, dates and rules with code | No model |
| Verifier | Checks each claim against its source text | Local model first, Claude Haiku if unsure |
| Citation checker | Checks that links open and quotes exist in the source | Code, plus a small model |
| Critic | Looks for weak logic, missing views and bias | A different model from the writer |
| Approver | You | Not applicable |

The four checkers are shared by all modules. They are described in [04](04-quality-gate.md).

## Four team patterns

| Pattern | How it works | Used for |
|---|---|---|
| Pipeline | One step after another | Email sorting, file moves, meeting notes |
| Fan-out | Specialists work at the same time, then combine | Research, digest, lead lists |
| Debate | Two sides argue, a judge decides | Stock research, pricing, big decisions |
| Watch | Check, compare with last time, alert on change | Radar, competitors, renewals |

## The job contract

Every agent receives and returns the same structured record. This keeps modules compatible and lets any engine do any step.

```json
{
  "job_id": "01JH...",
  "module": "r2",
  "task": "Compare three vector databases for laptop use",
  "privacy": "public",
  "gate": "G2",
  "budget": { "claude_tokens": 60000, "max_agents": 3, "minutes": 15 },
  "inputs": [{ "ref": "rag:r2/abc123", "trust": "untrusted" }],
  "output": {
    "summary": "...",
    "claims": [
      { "text": "...", "source_ids": ["abc123"], "confidence": 0.8 }
    ],
    "actions": [
      { "type": "email.draft", "risk": "A1", "payload": {} }
    ],
    "open_questions": []
  }
}
```

`privacy` decides which engines may see the data. `gate` decides how much checking happens. `risk` decides whether you must approve. The values are explained in [05](05-model-pipeline.md), [04](04-quality-gate.md) and [10](10-security-privacy-approvals.md).

## Job states

```mermaid
stateDiagram-v2
    [*] --> Queued
    Queued --> Planning
    Planning --> Working
    Working --> Checking
    Checking --> Working: problems found, two tries at most
    Checking --> WaitingForYou: action needs approval
    Checking --> Done: nothing to approve
    WaitingForYou --> Done: approved and carried out
    WaitingForYou --> Cancelled: rejected
    Working --> Paused: limit or network problem
    Paused --> Working: engine is back or fallback chosen
    Working --> Failed: budget used up
    Failed --> [*]
    Done --> [*]
    Cancelled --> [*]
```

## How fallback works inside a team

```mermaid
sequenceDiagram
    participant Agent
    participant GW as Model gateway
    participant Claude
    participant Local as Local model
    participant Free as Free cloud
    participant Q as Queue

    Agent->>GW: Task, privacy class, needed quality
    GW->>Claude: Try the preferred engine
    alt Claude answers
        Claude-->>GW: Result
    else Limit reached or offline
        alt Task is simple enough for a local model
            GW->>Local: Same task, smaller steps
            Local-->>GW: Result marked as fallback
        else Data is public
            GW->>Free: Same task
            Free-->>GW: Result marked as fallback
        else Needs Claude quality and data is private
            GW->>Q: Hold until the limit resets
        end
    end
    GW-->>Agent: Result, or "waiting" with a reason
```

A result made by a fallback engine is always labelled, and it always gets a stricter check. The system never quietly swaps in a weaker model for an important answer.

## Two places a swarm can run

| Where | When it is used | How |
|---|---|---|
| Inside Claude Code | You are working interactively | The module's skill starts Claude Code subagents |
| Inside `hive-core` | Scheduled jobs, web console, Codex, fallback | The runner follows the module's `swarm.yaml` |

Both read the same role descriptions, so there is one definition for each agent.

## Example team definition

```yaml
module: r2
name: Deep web research
pattern: fan-out
roles:
  planner:     { tier: T5, prompt: prompts/planner.md }
  searcher:    { tier: T2, count: 3, tools: [searxng, crawl4ai] }
  reader:      { tier: T2, tools: [] }
  synthesizer: { tier: T5, prompt: prompts/synth.md }
gate: G2
limits:
  claude_tokens: 60000
  max_agents: 3
  retries: 2
```

## Safety rules for every team

1. An agent that reads untrusted text, such as email or web pages, gets no tools that can send, delete or run code.
2. Agents pass structured records to each other, not free-form orders.
3. Every loop has a limit. The default is two repair tries.
4. Every job has a token and time budget. When it runs out, the job stops and shows what it has.
5. Every agent step is logged with its engine, token count and sources.
