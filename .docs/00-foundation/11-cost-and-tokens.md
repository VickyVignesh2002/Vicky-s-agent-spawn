# 11. Cost and token strategy

Status: the methods are in place. The automatic budget was part of the older service idea, so watch your limit with `/usage` in Claude Code or the P1 module.

## What you pay

| Item | Cost |
|---|---|
| Claude subscription | The main payment |
| GLM coding plan | Already paid, planned until 27 March 2027. Not needed after that. |
| Local models, search, speech, video, database | Free, plus electricity |
| Free cloud models | Free within daily limits |
| Codex | Free with local models. Other use depends on a ChatGPT plan, which this design does not need. |
| GitHub private repository | Free plan is enough |
| Tailscale | Free personal plan, please confirm before use |
| Live stock data | Left out. Zerodha's live data plan is ₹500 a month. |

## The scarce resource is your Claude limit

Anthropic's help page, updated 30 October 2026, says background use through `claude -p` and the Agent SDK draws from the same subscription limit as your normal use. So every scheduled job competes with your own work.

The same page says Max, Ultra and Team plans include some monthly API credit. It does not name Pro. I do not know which plan you have, so the design does not count on credit.

## Where the savings come from

```mermaid
flowchart TB
    A["All work"] --> B["Code handles rules and duplicates"]
    B --> C["Cache: same input, same answer"]
    C --> D["Local models sort and shorten"]
    D --> E["RAG sends only the best passages"]
    E --> F["Claude sees a small, clean task"]
    F --> G["Short structured answer"]
```

| Method | Example |
|---|---|
| Filter first | 200 emails become 12 that need thought |
| Shorten before sending | A 30-page PDF becomes 8 passages |
| Cache | The same web page is not read twice in a day |
| Right-sized model | Haiku or a local model for checks, Opus only when it matters |
| One collection run | Digest, competitors and radar share one crawl |
| Small tool lists | Each agent loads only the MCP tools it needs |
| Short sessions | One job for each session, with a handoff note |
| Structured output | Fields, not long paragraphs, between agents |
| Agent limits | Three at once by default. Each extra agent repeats context. |
| Quiet hours | Heavy jobs avoid your working time |

## Watching your limit

There is no automatic budget. Type `/usage` in Claude Code to see your current limit, or ask P1 for a report. When you are near the limit, save a handoff and continue in another engine.

Anthropic does not publish an exact token count for a plan, so any number of tokens left is an estimate.

## What the usage page shows

P1 draws these from Claude Code telemetry, `ccusage` and Hive's own ledger:

- Claude use by module, model, project and day
- The share of work done by code, local, free cloud and Claude
- Tokens for each useful result, such as "tokens per approved draft"
- The most expensive prompts, and what to change
- Repeated context that could be cached or removed
- Time until the limit resets
- Estimated API value of your use, compared with your plan price

Claude Code's own cost numbers are estimates made on your computer, so this page labels them as estimates.

## Should you change your plan?

P1 answers this each month, using the plan price from P2:

| Pattern | Advice |
|---|---|
| You rarely pass half the limit | A smaller plan may be enough |
| You hit the limit in most weeks, even after savings | A larger plan may be worth it |
| You hit it only because of background jobs | Move those jobs to local models first |

## Keep it single-user

Anthropic does not allow others to use your plan through an app you run. If you ever share Hive, it must use API keys, and that is a separate cost.
