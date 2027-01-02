---
id: p9
name: Stock research and paper trading
skill: hive-stocks
description: Use when the user asks about stocks, markets, filings, which company or market to study, a trade idea, backtest, portfolio risk or paper trades.
privacy: private
gate: G3
---

# P9. Stock research and paper trading

Studies markets and companies, argues both sides, and applies risk limits with code. It records paper trades only. It is not a SEBI-registered adviser, and you place any real order yourself.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/09-stock-research/README.md), [technical](../../../.docs/10-personal/09-stock-research/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Market view](tasks/market-view.md) | "How does the Indian market look today?" | A1 |
| [Which market could I study?](tasks/choose-market.md) | "Which market can I invest in from where I live?" | A1 |
| [Companies to study](tasks/company-ideas.md) | "Suggest companies worth studying in this sector" | A1 |
| [Full study and debate](tasks/company-study.md) | "Is this company worth studying? Show both sides" | A1 |
| [Event plan](tasks/event-plan.md) | "Prepare a plan for next week's results" | A1 |
| [Test an idea on past data](tasks/test-idea.md) | "Backtest this rule" | A1 |
| [Paper trade or copy-ready ticket](tasks/paper-trade.md) | "Add this as a paper trade" | A1 |
| [Review risk and results](tasks/review-results.md) | "How are my paper trades doing?" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Data keeper](agents/data-keeper.md) | `hive-worker` | Loads prices that main has saved and checks dates, splits, gaps and currency. |
| [Market analyst and market chooser](agents/market-analyst.md) | `hive-researcher` | Describes market conditions and compares which markets you could study. |
| [Filings reader](agents/filings-reader.md) | `hive-reader` | Extracts facts from saved company filings and results. |
| [Event and alternative data analyst](agents/event-and-alt-data-analyst.md) | `hive-researcher` | Tracks dated events and public signals such as launches and job posts. |
| [Persona debater](agents/persona-debater.md) | `hive-reader` | Argues one assigned view. Runs once for each view: bull, bear, value, growth, quality, technical or risk. |
| [Idea tester](agents/idea-tester.md) | `hive-worker` | Tests clear rules on past data and looks for false results. |
| [Portfolio and risk officer](agents/risk-officer.md) | `hive-worker` | Calculates paper position size and blocks anything above your limits. |
| [Paper trader and scorekeeper](agents/paper-trader.md) | `hive-worker` | Records pretend trades and scores every finished forecast. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G3`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p9/`

## Needed from you

- Your residence and NRI status, confirmed with your bank or a tax adviser
- Goal, time frame and the largest fall you accept
- A Claude session for the NSE connector, or another price source
