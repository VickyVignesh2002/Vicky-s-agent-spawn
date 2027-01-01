# R3. Continuous Monitoring and Radar: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/03-radar](../../../modules/research/03-radar/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: proposal. The simple version is in [README.md](README.md). R3 runs the watching half of the shared Collector engine. Other modules ask R3 to add a watch. They do not run their own crawler.

## Agent team

Pattern: watch. Most members are plain code, called agents here only because they fill a role in the team.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Watch planner | Turns "watch this" into a source, interval and rule | T1, T5 for hard cases | `watch_add` | Add a blocked site |
| Scheduler | Starts due checks and spreads the load | T0 | `watch_run` | Exceed site limits |
| Fetcher | Gets the feed, page or database result | T0 | changedetection.io, feed reader, Crawl4AI | Log in, ignore robots rules |
| Change finder | Compares with the last good copy | T0 | Snapshot store | Judge importance |
| Deduplicator | Joins items about the same event | T0, T1 for close cases | Embeddings | Delete the originals |
| Scorer | Calculates importance and the reason | T0, T1 for topic fit | Your feedback | Send alerts |
| Explainer | Writes one or two lines on what changed | T1, T4 only if you allow it | None | Add facts that are not in the change |
| Dispatcher | Sends items to modules and alerts | T0 | `changes_since`, notices | Exceed the daily alert limit |
| Health monitor | Finds broken or silent watches | T0 | Run history | Change a watch without showing you |

## Flow

```mermaid
flowchart TB
    T["Schedule"] --> D["Due watches"]
    D --> R{"Allowed by robots rules and site limit?"}
    R -->|"no"| SK["Skip and log"]
    R -->|"yes"| F["Fetch"]
    F --> OK{"Good response?"}
    OK -->|"no"| H["Health monitor"]
    OK -->|"yes"| C{"Real change?"}
    C -->|"no"| N["Save check time only"]
    C -->|"yes"| S["Save before and after"]
    S --> DD["Join duplicates"]
    DD --> SC["Score 0 to 100"]
    SC --> G["Gate G1"]
    G --> Z{"Score"}
    Z -->|"85 or more"| A["Alert now"]
    Z -->|"40 to 84"| DG["Daily digest P5"]
    Z -->|"under 40"| AR["Archive only"]
    G --> M["Send to W4, P9, R1, R4 as set"]
```

### How a change is scored

| Factor | Points | Example |
|---|---|---|
| Type of field changed | 0 to 35 | Price or legal text scores more than a footer |
| Fit with your watch rule | 0 to 25 | The word "limit" changed, and you asked for it |
| Source quality | 0 to 15 | Official notice scores more than a repost |
| Size and rarity | 0 to 15 | First change in six months |
| Your past feedback | -10 to +10 | You marked similar items as useful |

The total is kept between 0 and 100. These starting points are my proposal and will be tuned with your feedback. The score is calculated by code, and the reason lists its factors.

## Sequence

```mermaid
sequenceDiagram
    participant S as Scheduler
    participant F as Fetcher
    participant C as Change finder
    participant L as Local model
    participant G as Gate
    participant D as Dispatcher
    participant W as W4 Competitor Watcher
    actor You

    S->>F: Pricing page watch is due
    F->>F: Check robots rules and last visit
    F->>C: New copy
    C->>C: Ignore ads, dates and layout
    C->>L: Only the changed lines
    L-->>C: Field type and a short explanation
    C->>G: Change, before and after
    G->>G: Explanation matches the change?
    G->>D: Passed, score 91
    par Module
        D->>W: Change record
    and Alert
        D-->>You: Notice with before and after
    end
    You->>D: Useful
    D->>D: Adjust the weight for this watch
```

## Model pipeline

```mermaid
flowchart LR
    A["T0 fetch and compare"] --> B["T0 hash and embedding match"]
    B --> C{"Clear result?"}
    C -->|"yes"| D["T0 score"]
    C -->|"no"| E["T1 decides same event or topic fit"]
    E --> D
    D --> F["T1 one-line explanation"]
    F --> G{"Top change and Claude allowed?"}
    G -->|"no"| H["Done"]
    G -->|"yes"| I["T4 explains the impact"]
    I --> H
```

| Step | First engine | Fallback | If the fallback is used |
|---|---|---|---|
| Fetch, compare, score | Code | None needed | Not applicable |
| Embeddings | bge-m3 on CPU | `qwen3-embedding:0.6b` with its own index | Collection is rebuilt |
| Same-event decision | T1 | Keep items separate | You may see a duplicate |
| Explanation | T1 | Show the raw before and after | No explanation text |
| Impact note | Off, or T4 | Skip | No effect on alerts |

With the default settings R3 uses no Claude tokens. A hard watch request can use T5 once, and only after you agree.

## RAG

```mermaid
flowchart LR
    CH["Accepted changes"] --> T["Short text with date and source"]
    T --> R3[("Collection r3")]
    SN["Full page copies"] --> FS["File store, not embedded"]
    R3 --> P5["P5 digest"]
    R3 --> W4["W4 competitors"]
    R3 --> P9["P9 stocks"]
    R3 --> R4["R4 concept"]
    EN[("shared/entities")] --> SC["Scorer and deduplicator"]
```

| Item | Choice |
|---|---|
| Collection | `r3`, privacy `public` |
| Content | Change records and event summaries, not whole pages |
| Metadata | `watch_id`, `event_id`, `type`, `entity_id`, `score`, `seen_at`, `source_url`, `source_type` |
| Readers | R3, P5, W4, P9 and R4 |
| Other modules | Receive items through `send_to`. They cannot search `r3` unless you add them in `rag.yaml`. |
| Expiry | News after 90 days. Prices, rules and patents are kept. |
| Private watches | A watch marked `work` keeps its records out of `r3` and goes only to the module you name |

## Data tables

| Table | Key fields |
|---|---|
| `watches` | `watch_id`, `type`, `source`, `rule`, `interval`, `send_to`, `privacy`, `enabled` |
| `checks` | `watch_id`, `checked_at`, `result`, `http_status`, `duration_ms` |
| `snapshots` | `snapshot_id`, `watch_id`, `hash`, `path`, `taken_at` |
| `changes` | `change_id`, `watch_id`, `before_id`, `after_id`, `field`, `score`, `reason` |
| `events` | `event_id`, `title`, `first_seen`, `item_count` |
| `feedback` | `change_id`, `useful`, `given_at` |
| `deliveries` | `change_id`, `target`, `sent_at` |

`deliveries` has one row for each change and target, so nothing is sent twice after a restart.

## Checks

Default level: G1.

| Checker | Rules for this module |
|---|---|
| Validator | Both copies exist. Dates are in order. The price has a currency. The item was not sent before. |
| Local critic | Does the explanation say only what the changed lines show? Is this only a layout change? |
| Citation checker | Runs for instant alerts: the page is fetched a second time to confirm the change |
| Verifier | Runs in the receiving module when it writes a report from the change |

The second fetch matters for prices. Some sites show different prices by country, device or test group. R3 saves the region and time, and marks the price as "seen from this laptop".

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Custom MCP | `hive-radar` | All modules | `watch_add`, `watch_run`, `changes_since` |
| MCP | `hive-rag`, `hive-local`, `hive-gate` | Team | Memory, local models, checks |
| MCP | arxiv-mcp-server, paper-search-mcp | Fetcher | Publication alerts |
| MCP | github-mcp-server | Fetcher | Release alerts |
| MCP | Hugging Face connector | Fetcher, in Claude sessions | New models and papers |
| MCP | mcp-searxng | Fetcher | Topics with no feed |
| MCP | playwright-mcp | Fetcher | Pages that need a browser |
| Skill | `kwp: enterprise-search/digest` | Explainer | Digest format |
| Skill | `ali: pulse` | Watch planner | Topic watch ideas |
| Skill | `ali: patent` | Watch planner | Patent search terms |
| Skill | `sci: database-lookup` | Watch planner | Public database queries |
| Custom skill | `hive-radar` | All agents | Watch types, scoring, alert rules |
| Tool | changedetection.io | Fetcher, change finder | Page changes |
| Tool | Own feed reader or Miniflux | Fetcher | Feeds |
| Tool | RSSHub | Fetcher, optional | Feeds for sites without one, if their terms allow it |

Patent and clinical-trial sources must have free, permitted access. I have not confirmed any yet, so they are chosen in the build plan.

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Check a public page or feed | A0 | Not needed |
| Add, edit or pause a watch | A1 | Restore the earlier watch |
| Send a notice to you | A1 | Dismiss it |
| Start a deeper job in another module | A1, within that module's budget | Cancel the job |
| Share an alert with another person | A2 | Not possible after sending |

## When things fail

| Problem | What happens |
|---|---|
| Laptop was asleep | Each missed watch runs once |
| A site returns errors | Waits longer each time, then marks the watch unhealthy |
| Page layout changed | The watch is paused and shows you a suggested fix |
| An empty page is returned | It is not treated as "everything was removed". The old copy stays. |
| Too many changes at once | They are joined in one item, and the alert limit holds |
| A site forbids automated access | The watch is disabled with the reason |

## Tests before it goes live

1. Twenty saved page pairs give the right answer for real change or no real change.
2. Twelve articles about one event become one item.
3. A planted price change reaches the console and W4 exactly once.
4. An empty or blocked page does not create a false alert.
5. A site that blocks crawling in its robots file is never fetched.
6. A simulated two-day sleep causes one run for each watch.
7. A week of normal use shows zero Claude tokens with the default settings.
