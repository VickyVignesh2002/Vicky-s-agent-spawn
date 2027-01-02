# R3. Continuous Monitoring and Radar

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/03-radar](../../../modules/research/03-radar/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

You tell this module what to keep an eye on. It checks on a schedule, compares with last time, and tells you only when something important changed. It is the one watcher for the whole system, so other modules do not each crawl the same pages.

## What it covers

| Part | What it does | Source |
|---|---|---|
| Scheduled crawls | Checks feeds, pages and databases at set times | Your list |
| Deduplication | Joins many articles about one event into a single item | Your list |
| Alerts | Sends urgent changes now and the rest in a daily list | Your list |
| Competitor pricing and launch watches | Spots changes in prices, plans and product pages, then passes them to W4 | Your list |
| Regulatory change feeds | Watches official notices and shows what text changed | Your list |
| News briefings | Groups news by topic and passes it to P5 | Your list |
| Patent alerts | Watches names, companies and topics in patent sources | Your list |
| Clinical-trial alerts | Watches new trials and status changes | Your list |
| Publication alerts | Watches authors, topics and key papers for R1 | Your list |
| Importance score | Rates each change from 0 to 100 and explains why | Added by me |
| Learning from you | "Useful" and "Not useful" buttons adjust the score | Added by me |
| Watch health | Warns you when a watch has stopped working | Added by me |
| Release watch | Follows versions of tools that Hive depends on | Added by me |

## How it helps you

Example: you watch a competitor's pricing page, a regulator's notice page, and papers on agent routing.

- On Monday the pricing page changes its footer. R3 ignores it.
- On Tuesday one plan's price changes. R3 saves the old and new versions, scores it high, and tells you and W4.
- On Wednesday twelve sites report the same AI release. You see one item with twelve links.

Benefits:

- You stop checking the same pages by hand.
- You see what changed, with before and after.
- It uses almost no Claude tokens, because code does most of the work.
- One crawl serves the digest, competitors, stocks and research.

## What you will see

The numbers are examples.

```text
+--------------------------------------------------------------------+
| RADAR      42 watches   40 healthy   2 need attention    [+ Watch]  |
+------+----------------------------------------------+--------------+
| 91   | Competitor A: Pro plan price changed          | [Before/After]|
|      | Why: price field changed, you follow this     | Useful? Y N  |
| 74   | Regulator: new draft notice, 2 changed parts  | [Open]       |
| 58   | 3 new papers on agent routing                 | [Send to R1] |
| 22   | 12 articles on one model release (joined)     | In digest    |
+------+----------------------------------------------+--------------+
| NEEDS ATTENTION: "Vendor B pricing" page layout changed   [Fix]     |
| Claude tokens this week: 0       Local: 210k                        |
+--------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Phase 0 core | Schedule, jobs, RAG and alerts | Not built |
| changedetection.io | Page change tracking | Not installed |
| Feed reader, ours or Miniflux | News and blog feeds | Not installed |
| SearXNG and Crawl4AI | Finding and reading pages without feeds | Not installed |
| arXiv and paper search MCP servers | Publication alerts | Not installed |
| Patent and trial sources | Patent and clinical-trial alerts | To be chosen and checked before building |
| The laptop being on | Checks do not run while it is off | Your choice |

## How to configure it

```yaml
# config/modules/r3.yaml
enabled: true
engine: local                  # Claude is used only if you allow it below
gate: G1
schedule: "every 6 hours"
catch_up: once                 # after sleep, run one time only
alerts:
  instant_score: 85            # notify now
  digest_score: 40             # show in P5
  max_instant_per_day: 5
crawl:
  respect_robots: true         # cannot be turned off
  min_minutes_per_site: 60
  max_pages_per_run: 200
use_claude_for_top_changes: false
watches:
  - id: agent-routing-papers
    type: publication
    query: "LLM agent routing"
    every: daily
    send_to: [r1, p5]
  - id: example-pricing
    type: page
    url: "https://example.com/pricing"
    watch_for: [price, plan, limit]
    every: daily
    send_to: [w4]
```

| You want | Change |
|---|---|
| Fewer alerts | Raise `instant_score` |
| A new watch | Say "watch this page for price changes", or use **+ Watch** |
| One topic checked more often | Change `every` for that watch |
| Silence at night | Set `quiet_hours` in `config/hive.yaml` |
| Better explanations of big changes | `use_claude_for_top_changes: true` |

## What it will not do

- It will not watch pages behind a login, or sites that forbid automated access, such as LinkedIn.
- It will not watch private people.
- It is not real time. It checks at intervals, and only while the laptop is on.
- It can miss a change if a site redesigns. Watch health will warn you, but not always at once.
- A regulatory alert tells you that text changed. It is not legal advice.
- It does not decide for you. W4, P9, R1 and others do the deeper work.

## Questions for you

| Question | Default |
|---|---|
| Which 10 topics, companies or pages matter most? | AI agents, RAG, local models, Claude and Ollama releases |
| Do you need patent and clinical-trial alerts soon? | No, these come after the other watches |
| How should urgent alerts reach you? | Windows notice and console |
