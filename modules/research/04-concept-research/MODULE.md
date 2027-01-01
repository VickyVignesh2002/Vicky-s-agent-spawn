---
id: r4
name: Concept research
skill: hive-concept
description: Use when the user brings any idea or decision and wants a team of experts, pros and cons for each layer, a debate, and a go or no-go memo.
privacy: private
gate: G2
---

# R4. Concept research

Takes any idea, chooses the experts it needs, and lets them work separately at the same time. They debate, a critic attacks the result, and you get a decision memo with every layer open to read.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/30-research/04-concept-research/README.md), [technical](../../../.docs/30-research/04-concept-research/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Full concept study](tasks/full-study.md) | "I have an idea: private AI assistants for small clinics. Study it." | A1 |
| [Quick look](tasks/quick-look.md) | "Quick opinion: is this idea worth a weekend?" | A1 |
| [Check a decision on three tracks](tasks/decision-tracks.md) | "Check this decision from the legal, financial and technical side" | A1 |
| [Debate](tasks/debate-only.md) | "Argue for and against using only local models" | A1 |
| [Show the research monitor](tasks/show-layers.md) | "Show me what each expert thinks so far" | A0 |
| [Record the decision and watch its assumptions](tasks/record-and-watch.md) | "Save this decision and watch the main assumptions" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Framer and expert gate](agents/expert-gate.md) | `hive-planner` | Turns a rough idea into a clear question and picks the experts that help. |
| [Legal expert](agents/legal-expert.md) | `hive-researcher` | Studies rules, licences, contracts and data protection for the concept. |
| [Financial expert](agents/financial-expert.md) | `hive-researcher` | Studies cost, price, cash need and break-even. |
| [Technical expert](agents/technical-expert.md) | `hive-researcher` | Studies feasibility, design, build or reuse, and technical risk. |
| [Optional expert](agents/optional-expert.md) | `hive-researcher` | Plays one extra expert chosen by the gate: market, user, security, operations, ethics or a domain. |
| [Model builder and record keeper](agents/model-builder.md) | `hive-worker` | Calculates the numbers and saves every layer as its own file. |
| [Debater](agents/debater.md) | `hive-writer` | Argues one side with the same evidence table. It runs once as supporter and once as sceptic. |
| [Judge and memo writer](agents/memo-writer.md) | `hive-writer` | Says what is settled and what is open, then writes the decision memo. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/r4/`

## Needed from you

- Nothing. You only need an idea.
- Legal, tax and medical points need a qualified person before you act.
