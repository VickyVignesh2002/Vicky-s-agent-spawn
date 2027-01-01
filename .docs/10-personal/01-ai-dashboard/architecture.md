# P1. Personal AI dashboard: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/01-ai-dashboard](../../../modules/personal/01-ai-dashboard/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Simple version: [README.md](README.md). Shared parts: [system architecture](../../00-foundation/02-system-architecture.md), [cost and tokens](../../00-foundation/11-cost-and-tokens.md).

Most of this module is plain code. Models are used only to explain numbers in words.

## Agent team

Pattern: pipeline, with a small weekly advice team.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Usage collector | Reads telemetry, ccusage output and the Hive ledger | T0 | Local files, SQLite | Read prompt text |
| Project tracker | Collects status from GitHub, folders and manual entries | T0 | `github-mcp-server` or `gh`, read only | Change a repository |
| Project summarizer | Writes one line on status and next step | T1 | `rag_search` on `p1` | Invent a deadline |
| Waste finder | Detects patterns such as repeated context or an oversized model | T0 | SQLite | Apply a change |
| Savings adviser | Turns patterns into a ranked list of actions | T2, or T5 if allowed | Ledger facts only | Apply a change |
| Plan fit analyst | Compares use with the plan each month | T0, T1 for wording | Ledger, P2 facts | Change or cancel a plan |
| Dashboard builder | Prepares chart data for the page | T0 | SQLite | Call a model |

## Flow

```mermaid
flowchart TB
    subgraph Sources["Sources"]
        OT["Claude Code telemetry"]
        CU["ccusage"]
        LG["Hive ledger"]
        GH["GitHub and folders"]
        MO["Facts from P2 and P5"]
    end
    OT --> UC["Usage collector"]
    CU --> UC
    LG --> UC
    UC --> MR["Merge and remove double counts"]
    MR --> DB[("SQLite usage tables")]
    GH --> PT["Project tracker"] --> PS["Project summarizer"] --> DB
    MO --> DB
    DB --> WF["Waste finder"] --> SA["Savings adviser"]
    DB --> PF["Plan fit analyst"]
    SA --> GT["Gate G0 or G1"]
    PF --> GT
    GT --> UI["Dashboard"]
    DB --> UI
    UI --> AQ["Approval queue for setting changes"]
```

## Sequence

Weekly advice, including one approved change.

```mermaid
sequenceDiagram
    participant Clock as Scheduler
    participant UC as Usage collector
    participant WF as Waste finder
    participant SA as Savings adviser
    participant GT as Gate
    participant UI as Dashboard
    actor You

    Clock->>UC: Sunday run
    UC->>UC: Import telemetry, ccusage and ledger
    UC->>WF: Totals by job, model and project
    WF->>WF: Apply waste rules
    WF->>SA: Patterns with measured tokens
    SA->>GT: Ranked savings with evidence
    GT->>GT: Recalculate every number
    GT-->>UI: Checked list
    UI-->>You: Show savings
    You->>UI: Apply item 1
    UI-->>You: Show the exact YAML change
    You->>UI: Confirm
    UI->>UI: Save to Git and watch the effect for 7 days
```

### Waste rules, first version

| Rule | Signal | Suggested action |
|---|---|---|
| Oversized model | Opus used for a job that passes on a lower tier | Move that step down one tier |
| Repeated file | The same file is read many times in a session | Save a summary or use RAG |
| Long session | Context grows while little output is produced | Hand off and start a new session |
| Heavy tool list | Many tools loaded, few used | Limit MCP servers for that agent |
| Failed loops | Repair tries often reach the limit | Fix the prompt or the validator |
| Background pressure | Scheduled jobs run close to the limit | Move them to local or to quiet hours |

## Model pipeline

```mermaid
flowchart LR
    N["Numbers"] --> C0["T0 code calculates"]
    C0 --> W{"Needs words?"}
    W -->|"no"| CH["Chart or table"]
    W -->|"short line"| T1["T1 local"]
    W -->|"weekly advice"| T2["T2 local MoE"]
    T2 --> OK{"Passes checks?"}
    OK -->|"no, and budget allows"| T5["T5 Claude Sonnet"]
    OK -->|"yes"| OUT["Dashboard"]
    T5 --> OUT
    T1 --> OUT
```

| Step | Preferred | Fallback |
|---|---|---|
| Import, totals, charts | T0 | None needed |
| Project line | T1 | Show raw facts without a sentence |
| Weekly advice | T2 | T5 if allowed, otherwise rule text without wording |
| Plan fit | T0 and T1 | Table only |

Usage data is `private`, so the free cloud is never used here.

## RAG

Collection `p1`. Numbers are not stored here. They stay in SQLite.

```mermaid
flowchart LR
    A["Project notes and README files"] --> S["Secret scan"]
    S --> C["Split by headings"]
    C --> E["bge-m3"]
    E --> P1[("Collection p1")]
    R["Weekly usage summaries"] --> E
    P1 --> Q["Project summarizer"]
    P1 --> D["P5 digest, read only"]
```

| Item | Value |
|---|---|
| Content | Project notes, README files, weekly summaries |
| Metadata | `project_id`, `source_path`, `date`, `privacy`, `generated_by_model` |
| Readers | P1, P5 |
| Expiry | Notes while the project exists, weekly summaries 365 days |

## Data tables

| Table | Main fields |
|---|---|
| `usage_events` | `id`, `time`, `source`, `engine`, `model`, `module`, `project_id`, `tokens_in`, `tokens_out`, `cache_read`, `cost_estimate`, `job_id` |
| `usage_daily` | `date`, `model`, `module`, `totals` |
| `limit_windows` | `started_at`, `ended_at`, `tokens_seen`, `limit_hit` |
| `projects` | `id`, `name`, `goal`, `status`, `next_step`, `last_activity`, `source` |
| `savings` | `id`, `rule`, `evidence`, `expected_saving`, `state`, `measured_saving` |
| `health_checks` | `component`, `status`, `checked_at`, `message` |

`usage_events` has a unique key made from source, session and message. This prevents double counting when telemetry and ccusage report the same call.

## Checks

Default level: G0 for numbers, G1 for written advice. See [quality gate](../../00-foundation/04-quality-gate.md).

| Checker | What it checks here |
|---|---|
| Validator | Daily totals equal the sum of events. Percentages add up to 100. No negative or future values. |
| Verifier | Every number in a sentence matches a table row |
| Citation checker | Each saving links to the jobs that prove it |
| Critic | Would this saving lower quality? Is it based on enough days? |

Every cost is labelled "estimate".

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Custom MCP | `hive-core` | Dashboard | Jobs and approvals |
| Custom MCP | `hive-rag` | Project summarizer | Search project notes |
| Custom MCP | `hive-local` | Summarizer, adviser | Local models |
| MCP | `github-mcp-server` | Project tracker | Repository activity, read only |
| Skill | `kwp: productivity/task-management` | Project tracker | Task and next step format |
| Skill | `kwp: data/build-dashboard` | Dashboard builder | Dashboard structure |
| Skill | `wsh: kpi-dashboard-design` | Dashboard builder | Choosing useful measures |
| Skill | `local: dataviz` | Dashboard builder | Clear charts |
| Custom skill | `hive-dashboard` | All agents here | Opens the dashboard and answers usage questions |
| Tool | ccusage | Usage collector | Past Claude Code use |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Refresh numbers | A0 | Not needed |
| Update a project status | A1 | Previous value is kept |
| Apply a saving to a settings file | A1, always shown first | Git revert |
| Change, upgrade or cancel a Claude plan | Not available | You do this yourself |

## When things fail

| Problem | What happens |
|---|---|
| Telemetry is off | ccusage logs are used, and the page shows "delayed" |
| ccusage log format changes | Import stops, old data stays, a health warning appears |
| GitHub is offline | The last known status is shown with its date |
| Local model is busy | Numbers still load, sentences arrive later |
| Hive was stopped for days | Missed days are imported from logs |

## Tests before it goes live

1. Hive totals match ccusage for one full day.
2. One call reported by two sources is counted once.
3. A planted oversized job appears in the savings list.
4. An applied saving can be reverted.
5. The page opens with Claude and the internet switched off.
6. No prompt text or email text appears in the usage tables.
7. The limit estimate is always labelled as an estimate.
