# R2. Deep Web Research and Synthesis

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/02-deep-web](../../../modules/research/02-deep-web/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

You ask a question that needs many web pages to answer. This module plans the search, reads the pages, and checks whether independent sources agree. You get a short report where every claim links to its source. When sources disagree, it shows both sides.

"Deep web" here means deep research on public pages. It does not mean hidden or illegal sites.

## What it covers

| Part | What it does | Source |
|---|---|---|
| Multi-step browsing | Searches, reads, finds new questions, then searches again | Your list |
| Cross-checking | Looks for a second independent source for each key claim | Your list |
| Cited reports | Links each claim to a saved passage | Your list |
| Due diligence | Checks a company, product, tool or partner against a fixed list | Your list |
| Market entry briefs | Covers demand, rivals, rules, costs and ways in | Your list |
| Multi-source executive memos | Gives one page with the answer, reasons, risks and next step | Your list |
| Technology trends | Builds a timeline of what changed, and who says so | Your list |
| Policy backgrounds | Explains how a rule came about, from scattered articles and official texts | Your list |
| Source independence | Finds articles that copy each other and counts them once | Added by me |
| Stop rules | Ends the search when new pages add little, or the budget is used | Added by me |
| "What I could not find" | Lists open questions instead of guessing | Added by me |
| Refresh | Updates an old report and shows only what changed | Added by me |

## How it helps you

Example: you ask, "Is there a market in Oman for on-premise AI video safety systems?"

1. R2 splits this into demand, rules, competitors, prices and buyers.
2. It reads official pages first, then company pages and news.
3. It finds that one market-size number appears on five sites but comes from one press release. It counts that as one source and says so.
4. You get a two-page brief, a source list, and three questions that the web could not answer.

Benefits:

- You save hours of opening tabs and comparing pages.
- You can see how strong each claim is before you repeat it to a client.
- Other modules can reuse the findings, so the same page is not read twice.

## What you will see

The numbers are examples.

```text
+-------------------------------------------------------------------+
| DEEP WEB   Market entry: on-premise AI safety in Oman              |
| Type: (Brief) Memo  Due diligence  Trend  Policy    Depth: normal  |
+------------------------------+------------------------------------+
| PLAN                         | REPORT                             |
| [x] Demand        6 sources  | Claim one ...            [1][4]    |
| [x] Rules         4 sources  |   Cross-checked                    |
| [~] Competitors   3 sources  | Claim two ...            [2]       |
| [ ] Prices                   |   One source only                  |
| [ ] Buyers                   | Claim three ...          [3][7]    |
|                              |   Disputed, both views shown       |
+------------------------------+------------------------------------+
| Pages read 27   Independent sources 14   Claude tokens 31k of 60k  |
| [Stop and write now]  [Go deeper]  [Send to R4]                    |
+-------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Phase 0 core | Jobs, RAG, gate and approvals | Not built |
| SearXNG and mcp-searxng | Free web search | Not installed |
| Crawl4AI | Turns pages into clean text | Not installed |
| Playwright MCP | Pages that need a real browser | Available |
| Local small and MoE models | Reading and sorting pages | One small model installed |
| Claude | Planning and final writing | Ready |
| Free cloud models | Extra reading capacity for public pages | Accounts not checked |

## How to configure it

```yaml
# config/modules/r2.yaml
enabled: true
engine: auto
gate: G2
schedule: manual
default_type: memo             # memo, brief, due_diligence, trend, policy
depth:
  quick:  { rounds: 1, pages: 10 }
  normal: { rounds: 3, pages: 30 }
  deep:   { rounds: 5, pages: 80 }
default_depth: normal
stop_when:
  rounds_with_little_new: 2
  budget_used_percent: 85
sources:
  prefer: [official, primary, academic]
  block: []
  languages: [en]
  max_age_months: 24           # older pages rank lower
min_independent_sources: 2     # for a cross-checked label
budget:
  claude_tokens_per_run: 60000
```

| You want | Change |
|---|---|
| A fast answer | Choose `quick` for that request |
| Only official sources | Set `prefer` to `[official]` and ask for official only |
| Never use a certain site | Add it to `block` |
| Tamil or Arabic sources too | Add the language code to `languages` |
| Save your Claude limit | Pick the Free engine. Use it for public topics only. |

## What it will not do

- It will not get past logins, paywalls, CAPTCHAs or robots rules.
- It will not scrape LinkedIn or other sites that forbid it.
- It will not build a file on a private person. Due diligence covers companies, products and public roles.
- Due diligence here is a first screen. It does not replace a lawyer, an accountant or paid registry checks.
- Web search can miss things. "Not found" does not mean "does not exist".
- Market-size numbers on the web are often weak. They are shown with their original source and method, if known.

## Questions for you

| Question | Default |
|---|---|
| Which report type will you use most? | Executive memo |
| Which countries matter most? | India and Oman |
| How long should a normal report be? | Two pages and a source list |
