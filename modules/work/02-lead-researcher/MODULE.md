---
id: w2
name: Lead researcher
skill: hive-leads
description: Use when the user wants to find leads, define an ideal customer, check or score companies, prepare a sales call, draft outreach, or plan pricing.
privacy: work
gate: G2
---

# W2. Lead researcher

Finds companies that may need your product, checks the facts, scores them with reasons, and prepares calls, messages and prices. Research uses public pages only. Client notes stay in files for local models until employer_allows_claude is Yes in config/profile.local.yaml.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/20-work/02-lead-researcher/README.md), [technical](../../../.docs/20-work/02-lead-researcher/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Define the ideal customer](tasks/define-icp.md) | "Help me define who to sell to" | A1 |
| [Build and check a lead list](tasks/build-lead-list.md) | "Find 20 factories in Oman that may need camera safety" | A1 |
| [Pre-call brief](tasks/pre-call-brief.md) | "Prepare me to call Example Metals" | A1 |
| [Draft outreach](tasks/draft-outreach.md) | "Write a first mail to the top three leads" | A2 |
| [Pricing options](tasks/pricing-options.md) | "What price should I offer?" | A1 |
| [Client handling](tasks/client-handling.md) | "The client says we are too expensive. How do I answer?" | A0 |
| [Clean the lead table](tasks/lead-hygiene.md) | "Clean up my leads" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [ICP planner](agents/icp-planner.md) | `hive-planner` | Turns a description of the ideal customer into clear rules and a search plan. |
| [Source gatherer](agents/source-gatherer.md) | `hive-researcher` | Finds matching companies and public business facts. |
| [Lead scorer](agents/lead-scorer.md) | `hive-worker` | Scores each lead with code and keeps the lead table clean. |
| [Lead strategist](agents/lead-strategist.md) | `hive-planner` | Chooses who to contact first, with the best angle. |
| [Outreach writer](agents/outreach-writer.md) | `hive-writer` | Writes call briefs, short messages and replies to objections. |
| [Pricing strategist](agents/pricing-strategist.md) | `hive-planner` | Builds three price options with all assumptions shown. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/w2/`

## Needed from you

- What you sell, to whom and in which countries
- Employer permission: set employer_allows_claude in config/profile.local.yaml
- The mail address to use for outreach
