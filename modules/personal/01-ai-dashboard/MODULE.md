---
id: p1
name: AI dashboard
skill: hive-dashboard
description: Use when the user asks for their day, project status, AI usage, token spend, cost saving, or whether their Claude plan fits.
privacy: private
gate: G0
---

# P1. AI dashboard

Puts your day, your projects and your AI usage on one page. It also shows where tokens are wasted and what to change. Numbers come from scripts, so the page costs very little Claude use.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/01-ai-dashboard/README.md), [technical](../../../.docs/10-personal/01-ai-dashboard/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Daily overview](tasks/daily-overview.md) | "Show my day" | A0 |
| [AI usage and spend report](tasks/usage-report.md) | "How much Claude did I use this week?" | A0 |
| [Weekly savings advice](tasks/save-tokens.md) | "How can I use fewer tokens?" | A1 |
| [Monthly plan check](tasks/plan-check.md) | "Is my Claude plan right for me?" | A0 |
| [Project review](tasks/project-review.md) | "Which projects are stuck?" | A1 |
| [Health check](tasks/health-check.md) | "Is everything working?" | A0 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Usage collector](agents/usage-collector.md) | `hive-worker` | Collects token and session numbers from this laptop. |
| [Project tracker](agents/project-tracker.md) | `hive-worker` | Collects the current state of each project. |
| [Waste finder](agents/waste-finder.md) | `hive-worker` | Finds patterns in the usage table that waste tokens. |
| [Savings adviser](agents/savings-adviser.md) | `hive-writer` | Turns waste patterns into a short ranked list of actions. |
| [Plan fit analyst](agents/plan-fit-analyst.md) | `hive-worker` | Checks each month if the Claude plan and the GLM plan fit the real use. |
| [Dashboard builder](agents/dashboard-builder.md) | `hive-worker` | Builds one local HTML page from the checked tables. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G0`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p1/`

## Needed from you

- Your Claude plan and price
- Your list of projects
