---
id: r2
name: Deep web research
skill: hive-deep-web
description: Use when the user wants cited web research, cross-checking, due diligence, a market entry brief, an executive memo, or technology and policy background.
privacy: public
gate: G2
---

# R2. Deep web research

Answers a question by searching in rounds, reading sources and checking them against each other. It ends with a report in which each claim has a source or a clear label.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/30-research/02-deep-web/README.md), [technical](../../../.docs/30-research/02-deep-web/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Cited answer or executive memo](tasks/cited-answer.md) | "Research which vector database fits a laptop, and give me a one-page memo" | A1 |
| [Due diligence](tasks/due-diligence.md) | "Do due diligence on this company before I work with them" | A1 |
| [Market entry brief](tasks/market-entry.md) | "Should we enter the Oman factory safety market?" | A1 |
| [Technology trend](tasks/trend-tracker.md) | "How did small local models change in the last year?" | A1 |
| [Policy background](tasks/policy-background.md) | "Explain how the retail algo trading rules in India came about" | A1 |
| [Refresh an old report](tasks/refresh-report.md) | "Update last month's vector database memo" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Research planner](agents/research-planner.md) | `hive-planner` | Splits the question, picks source types and sets the stop rules. |
| [Web researcher](agents/web-researcher.md) | `hive-researcher` | Searches, opens pages and returns claims with exact quotes. |
| [Independence checker](agents/independence-checker.md) | `hive-reader` | Finds sources that copy each other and counts them as one. |
| [Cross-checker](agents/cross-checker.md) | `hive-researcher` | Looks for a second independent source, and for evidence against each key claim. |
| [Source keeper](agents/source-keeper.md) | `hive-worker` | Saves claims, tracks coverage and applies the stop rules with code. |
| [Report writer](agents/report-writer.md) | `hive-writer` | Writes the report from the claim table in the chosen format. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/r2/`

## Needed from you

- Nothing. It works with built-in web search.
- Private company facts that are not public cannot be found.
