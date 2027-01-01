---
id: w4
name: Competitor watcher
skill: hive-competitors
description: Use when the user wants to track competitors, compare prices, launches, ads or SEO, build a battlecard, or benchmark the market.
privacy: work
gate: G2
---

# W4. Competitor watcher

Follows rival companies on public pages, shows what really changed and suggests a response. Rival pages are public. Your own prices and plans stay in files for local models until employer_allows_claude is Yes in config/profile.local.yaml.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/20-work/04-competitor-watcher/README.md), [technical](../../../.docs/20-work/04-competitor-watcher/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Set up rivals to watch](tasks/set-up-watch.md) | "Watch this company: example.com" | A1 |
| [Check prices, launches and messages](tasks/check-changes.md) | "What did my competitors change?" | A1 |
| [Ads and creative review](tasks/ads-and-creative.md) | "What ads are they running?" | A1 |
| [SEO and content review](tasks/seo-content-review.md) | "What new content did they publish?" | A1 |
| [Build or refresh a battlecard](tasks/build-battlecard.md) | "Make a battlecard for Example Rival" | A2 |
| [Market analysis and benchmark](tasks/market-benchmark.md) | "Compare us with the market" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Watch planner](agents/watch-planner.md) | `hive-planner` | Chooses which public pages to check for each rival. |
| [Page collector](agents/page-collector.md) | `hive-researcher` | Reads the listed pages and returns dated facts. |
| [Change analyst](agents/change-analyst.md) | `hive-worker` | Compares new facts with the saved copy and removes noise. |
| [Market analyst](agents/market-analyst.md) | `hive-planner` | Explains launches, messages, adverts and content moves in simple words. |
| [Benchmark keeper](agents/benchmark-keeper.md) | `hive-worker` | Keeps one fair comparison table for features, prices and claims. |
| [Response advisor](agents/response-advisor.md) | `hive-planner` | Suggests up to two responses, or says that no action is needed. |
| [Battlecard writer](agents/battlecard-writer.md) | `hive-writer` | Keeps a one-page card for each rival that is fair and easy to use. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/w4/`

## Needed from you

- Names and websites of your competitors
- Your own product and price facts for comparisons
- Employer permission for private plans: employer_allows_claude in config/profile.local.yaml
