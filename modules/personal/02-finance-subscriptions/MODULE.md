---
id: p2
name: Finance and subscriptions
skill: hive-finance
description: Use when the user asks about money, bank statements, bills, renewals, subscriptions, savings, net worth, goals, or the best app or plan.
privacy: private
gate: G1
---

# P2. Finance and subscriptions

Reads statements that you export and shows where your money goes. It finds every subscription, warns before renewals and compares plans with what you really use. Bank data stays on this laptop by default.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/02-finance-subscriptions/README.md), [technical](../../../.docs/10-personal/02-finance-subscriptions/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Import statements](tasks/import-statements.md) | "Import my January statement" | A1 |
| [Subscription audit](tasks/subscription-audit.md) | "Find all my subscriptions" | A1 |
| [Bills and renewals](tasks/renewals-check.md) | "What renews this month?" | A1 |
| [Cash flow, savings, net worth and goals](tasks/money-overview.md) | "How am I doing with money?" | A0 |
| [Find the best app or subscription](tasks/find-best-plan.md) | "Find the best note app for my work" | A0 |
| [Year-end folder](tasks/year-end-folder.md) | "Prepare my year-end papers" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Statement importer](agents/importer.md) | `hive-worker` | Turns CSV and PDF statements into one clean table. |
| [Categorizer](agents/categorizer.md) | `hive-worker` | Labels each payment, with rules first and a local model second. |
| [Subscription detective](agents/subscription-detective.md) | `hive-worker` | Finds repeating payments, free trials, price rises and overlaps. |
| [Cash-flow and goals analyst](agents/cash-flow-analyst.md) | `hive-worker` | Calculates cash flow, savings rate, safe-to-spend, net worth and goal progress. |
| [App and plan scout](agents/plan-scout.md) | `hive-researcher` | Finds current plans, limits, prices and free or open-source choices. |
| [Fit analyst](agents/fit-analyst.md) | `hive-writer` | Matches needs with plans and says keep, change, cancel or unsure. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G1`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p2/`

## Needed from you

- Bank and card statements as CSV or PDF
- Goals, account values and main currency
