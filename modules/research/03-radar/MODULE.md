---
id: r3
name: Radar
skill: hive-radar
description: Use when the user wants to watch a topic, page, price, rule, patent, trial or paper, run due checks, see what changed, or get a news briefing.
privacy: public
gate: G1
---

# R3. Radar

Checks the sources you choose, compares them with the last copy, and reports only real changes. Other modules read its results, so nobody checks the same page twice.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/30-research/03-radar/README.md), [technical](../../../.docs/30-research/03-radar/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Add or change a watch](tasks/add-watch.md) | "Watch this pricing page for changes" | A1 |
| [Run the due checks](tasks/run-checks.md) | "Run the radar" | A1 |
| [News briefing](tasks/news-briefing.md) | "Brief me on AI agent news this week" | A1 |
| [Competitor price and launch watch](tasks/competitor-watch.md) | "Tell me when these competitors change prices or launch something" | A1 |
| [Regulation, patent, trial and paper alerts](tasks/rd-alerts.md) | "Alert me to new patents and rules on camera-based safety" | A1 |
| [Check watch health](tasks/watch-health.md) | "Which watches are broken?" | A1 |
| [Run on a schedule](tasks/set-schedule.md) | "Run the radar every 6 hours" | A0 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Watch planner](agents/watch-planner.md) | `hive-planner` | Turns 'watch this' into a source, an interval and a clear rule. |
| [Snapshot keeper](agents/snapshot-keeper.md) | `hive-worker` | Fetches due pages, saves copies and finds changes with code. |
| [Source scout](agents/source-scout.md) | `hive-researcher` | Searches for new items where there is no single page to compare, such as news, rules, patents, trials and papers. |
| [Change explainer](agents/change-explainer.md) | `hive-reader` | Groups items about one event, scores importance and explains the change in one or two lines. |
| [Second look](agents/second-look.md) | `hive-researcher` | Opens the page again before an urgent alert, to confirm the change. |
| [Briefing writer](agents/briefing-writer.md) | `hive-writer` | Writes the daily change list and the small files that other modules read. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G1`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/r3/`

## Needed from you

- Your first list of topics, companies or pages.
- There is no background service. Checks run when you ask, or through /loop or /schedule.
- Free patent and trial sources must be tested at the first use.
