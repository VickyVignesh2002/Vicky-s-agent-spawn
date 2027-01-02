---
id: w6
name: Work researcher
skill: hive-work-research
description: Use when the user asks a legal, compliance, finance, market or architecture question for work, or wants work documents compared.
privacy: work
gate: G2
---

# W6. Work researcher

Answers work questions about law, compliance, finance, markets and architecture, and helps with documents and interviews. Public sources may use any engine. Your own work files go only to local models until employer_allows_claude is Yes in config/profile.local.yaml.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/20-work/06-work-researcher/README.md), [technical](../../../.docs/20-work/06-work-researcher/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Legal and compliance question](tasks/legal-question.md) | "What are the data privacy rules for CCTV in Oman?" | A1 |
| [Contract and document review](tasks/contract-review.md) | "Compare these two contract versions" | A1 |
| [Finance question](tasks/finance-question.md) | "Explain this company's last results" | A1 |
| [Market, competitive and sales intelligence](tasks/market-intelligence.md) | "How big is the industrial safety AI market in the Gulf?" | A1 |
| [Enterprise and architecture choice](tasks/architecture-choice.md) | "Compare Qdrant and pgvector for our on-premise setup" | A1 |
| [Knowledge, interviews and document workflow](tasks/knowledge-and-themes.md) | "Find the main themes in this feedback" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Research planner](agents/research-planner.md) | `hive-planner` | Makes the question clear, sets the risk level and chooses specialists. |
| [Legal and compliance researcher](agents/legal-researcher.md) | `hive-researcher` | Finds official rules and explains them with country, issuer and date. |
| [Finance analyst](agents/finance-analyst.md) | `hive-worker` | Calculates ratios and cost questions from public or approved figures, using code. |
| [Market and sales researcher](agents/market-researcher.md) | `hive-researcher` | Finds market size, buyers, trends and rival facts. |
| [Architecture analyst](agents/architecture-analyst.md) | `hive-researcher` | Compares technical designs and vendors for your limits. |
| [Document worker](agents/document-worker.md) | `hive-worker` | Extracts, compares and summarises files, and groups comments into themes. |
| [Report writer](agents/report-writer.md) | `hive-writer` | Combines the findings into a short report with limits and unknowns. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/w6/`

## Needed from you

- Employer permission: set employer_allows_claude in config/profile.local.yaml
- Countries and rule sets that matter to you. Oman and India are assumed.
