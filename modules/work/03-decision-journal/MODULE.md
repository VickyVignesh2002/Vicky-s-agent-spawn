---
id: w3
name: Decision journal
skill: hive-decisions
description: Use when the user wants to record a decision, extract ADRs from sessions or Git, audit bias, run a post-mortem, or check calibration.
privacy: work
gate: G1
---

# W3. Decision journal

Saves important choices with their reasons, tests them for bias, and checks later if they were right. Records that contain client text are handled only by local models until employer_allows_claude is Yes in config/profile.local.yaml.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/20-work/03-decision-journal/README.md), [technical](../../../.docs/20-work/03-decision-journal/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Record a decision](tasks/record-decision.md) | "Log this decision: we use LanceDB" | A1 |
| [Extract ADRs automatically](tasks/extract-adrs.md) | "Find decisions in this project's Git history" | A1 |
| [End-of-session sweep](tasks/session-sweep.md) | "Sweep this session for decisions" | A1 |
| [Bias and blind-spot audit](tasks/bias-audit.md) | "Challenge this decision" | A1 |
| [Post-mortem review](tasks/post-mortem.md) | "Review decisions that are due" | A1 |
| [Calibration report](tasks/calibration-report.md) | "How good are my predictions?" | A1 |
| [Search decisions and check the trail](tasks/search-and-audit-trail.md) | "Why did we choose this, and was the record changed?" | A0 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Decision collector](agents/decision-collector.md) | `hive-worker` | Collects commits, notes and session text from listed projects only, and removes secrets. |
| [ADR extractor](agents/adr-extractor.md) | `hive-reader` | Finds decisions in cleaned text and fills the record fields. |
| [Record keeper](agents/record-keeper.md) | `hive-worker` | Writes accepted records, links related ones and keeps the audit chain. |
| [Bias auditor](agents/bias-auditor.md) | `hive-planner` | Asks about one-sided thinking, missing options and ignored risks. |
| [Opposite voice](agents/opposite-voice.md) | `hive-planner` | Makes the strongest fair case for the best rejected option. |
| [Calibration worker](agents/calibration-worker.md) | `hive-worker` | Compares how sure you were with what happened, using code. |
| [Review coach](agents/review-coach.md) | `hive-writer` | Guides a calm post-mortem and writes the lessons. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G1`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/w3/`

## Needed from you

- List of projects it may read. Only this folder is listed now.
- Employer permission before client sessions are read: employer_allows_claude in config/profile.local.yaml
