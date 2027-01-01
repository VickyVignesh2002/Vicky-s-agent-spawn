---
id: w5
name: Product to deployment
skill: hive-deploy
description: Use when the user wants to check if a product is ready, match it to leads, prepare a demo or proposal, or plan a deployment and handover.
privacy: work
gate: G2
---

# W5. Product to deployment

Checks what is really ready, matches it to the right leads, and prepares contact, demo, proposal, installation and handover. Private product and customer files go only to local models until employer_allows_claude is Yes in config/profile.local.yaml.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/20-work/05-product-to-deployment/README.md), [technical](../../../.docs/20-work/05-product-to-deployment/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Check product status](tasks/check-readiness.md) | "Is the camera safety product ready to sell?" | A1 |
| [Find the correct leads](tasks/match-leads.md) | "Who can we offer this to?" | A1 |
| [Contact a lead](tasks/contact-lead.md) | "Draft a message to Example Metals" | A2 |
| [Prepare a demo and proposal](tasks/demo-and-proposal.md) | "Prepare the demo and offer for Example Metals" | A2 |
| [Plan the deployment](tasks/plan-deployment.md) | "Plan the installation for this customer" | A1 |
| [Handover and feedback](tasks/handover-and-feedback.md) | "Create the handover pack and list site problems" | A2 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Status collector](agents/status-collector.md) | `hive-worker` | Collects release, test, issue and guide facts for one product version. |
| [Feature mapper](agents/feature-mapper.md) | `hive-planner` | Lists which features may be offered, and which may not. |
| [Lead matcher](agents/lead-matcher.md) | `hive-worker` | Matches ready features to leads from W2. |
| [Sales writer](agents/sales-writer.md) | `hive-writer` | Writes contact messages, demo scripts and proposals from ready features only. |
| [Deployment planner](agents/deployment-planner.md) | `hive-planner` | Plans the site survey, installation, tests and way back. |
| [Handover writer](agents/handover-writer.md) | `hive-writer` | Writes the handover pack and turns site problems into draft issues. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/w5/`

## Needed from you

- Products you want to sell, and who owns them
- Employer permission: set employer_allows_claude in config/profile.local.yaml
- Approved prices and the person who can approve an offer
- Leads from W2
