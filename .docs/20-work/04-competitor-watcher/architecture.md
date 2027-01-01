# W4. Competitor Watcher: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/04-competitor-watcher](../../../modules/work/04-competitor-watcher/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the simple view: [README.md](README.md). Shared parts are described in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [quality gate](../../00-foundation/04-quality-gate.md) and [model pipeline](../../00-foundation/05-model-pipeline.md).

Team pattern: **watch**, then **fan-out** when something important changes.

W4 does not crawl by itself. It registers its pages with [R3 Radar](../../30-research/03-radar/README.md) and receives only the changes. R3 fetches, removes duplicates and stores copies.

## Agent team

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Watch planner | Chooses which pages to watch and how often | T2 | `hive-radar` | Add a company without you |
| Noise filter | Drops layout, date and banner changes | T0, then T1 | None | Delete the saved copy |
| Price analyst | Turns price pages into a table and compares versions | T1 and T0 | None | Guess hidden prices |
| Product analyst | Explains launches and feature changes | T3 or T2 | `hive-rag` | Read rival accounts |
| Message analyst | Compares slogans, target groups and claims | T3 or T2 | None | State motives as facts |
| Ads analyst | Groups public adverts by theme and offer | T3 or T2 | `local_vision` | Estimate spend as fact |
| SEO analyst | Tracks new pages, topics and page structure | T0 and T2 | mcp-searxng, Crawl4AI | Claim true traffic |
| Benchmark keeper | Maintains the comparison table | T0 and T2 | SQLite | Fill a gap without a source |
| Suggestion expert | Proposes up to two responses, or none | T5 or T2 | `hive-rag` | Carry them out |
| Battlecard writer | Updates the one-page card | T5 or T2 | `hive-rag` | Publish |
| Shared gate | Checks changes, claims and ideas | T0 to T5 | `hive-gate` | Edit drafts |

Your own prices and plans are `work` data. When an agent needs them, the whole step moves to local models until your employer allows Claude.

## Flow

```mermaid
flowchart TB
    R3["R3 Radar finds a change"] --> NF["Noise filter"]
    NF -->|"not important"| AR["Archive only"]
    NF -->|"real change"| TY{"Kind of change"}
    TY --> P["Price analyst"]
    TY --> D["Product analyst"]
    TY --> M["Message analyst"]
    TY --> A["Ads analyst"]
    TY --> S["SEO analyst"]
    P --> BK["Benchmark keeper"]
    D --> BK
    M --> BK
    A --> BK
    S --> BK
    BK --> IM{"Important for you?"}
    IM -->|"low"| WK["Weekly summary"]
    IM -->|"medium or high"| SG["Suggestion expert"]
    SG --> BC["Battlecard writer"]
    BC --> GA["Gate"]
    GA --> AL["Alert with before and after"]
    GA --> WK
    AL --> YOU["You decide"]
    YOU --> W3["Decision saved in W3"]
```

## Sequence

```mermaid
sequenceDiagram
    participant R3 as R3 Radar
    participant Core as hive-core
    participant Team as Competitor team
    participant RAG as hive-rag
    participant Gate as Quality gate
    actor You

    R3->>Core: Price page changed, old and new copy
    Core->>Team: Start a small job
    Team->>Team: Code compares both versions
    alt Only layout changed
        Team->>Core: Archive, no alert
    else Price or plan changed
        Team->>RAG: Battlecard and your product facts
        RAG-->>Team: Allowed passages
        Team->>Team: Update table, write suggestion
        Team->>Gate: Change, claims and idea
        Gate->>Gate: Find both quotes in the saved copies
        Gate-->>You: Alert with before, after and source
        You->>Core: Accept battlecard change
        Core->>RAG: Save the new version
    end
```

## Model pipeline

```mermaid
flowchart LR
    CH["Change from R3"] --> DI["T0 compare text and tables"]
    DI --> T1["T1 real change or noise?"]
    T1 -->|"noise"| ST["Stop"]
    T1 -->|"real"| EX["T1 extract fields"]
    EX --> AN["T3 or T2 explain the change"]
    AN --> OW{"Needs your own plans?"}
    OW -->|"no"| T5["T5 suggestion"]
    OW -->|"yes"| T2["T2 local suggestion"]
    T5 --> G["Gate G2"]
    T2 --> G
```

| Step | First choice | Fallback |
|---|---|---|
| Compare versions | T0 | None needed |
| Noise check | T1 | Simple size and position rules |
| Explain public change | T3 | T2, then T4 |
| Read advert images | `qwen3-vl:2b` | Save for you to view |
| Suggestion | T5 without work data, T2 with it | T2 with a stricter check |
| Battlecard | T5 or T2 | Keep the old card and add a "changed" note |

Most days have no important change, so most days use no Claude tokens.

## RAG

```mermaid
flowchart LR
    SN["Changed pages from R3"] --> TG["Tag company, kind, date"]
    BC["Approved battlecards"] --> TG
    TG --> CH["Split, tables stay whole"]
    CH --> EM["bge-m3 embeddings"]
    EM --> W4[("Collection w4")]
    W4 --> RD["Readers: W4, W2, W5, W6"]
    R3[("r3 radar items")] --> ASK["W4 questions"]
    EN[("shared/entities")] --> ASK
    KN[("shared/knowledge")] --> ASK
    W4 --> ASK
```

| Item | Value |
|---|---|
| Collection | `w4`. Pages are tagged `public`, and your battlecards are tagged `work`. |
| Goes in | Changed page text, launch notes, ad descriptions, approved battlecards |
| Stays out | Unchanged pages and raw layout code |
| Metadata | `company_id`, `kind`, `url`, `seen_on`, `version`, `importance`, `privacy` |
| Read by | W4, W2, W5, W6 |
| Expiry | Pages 365 days. Price history is kept in tables without expiry. |

## Data tables

| Table | Main fields |
|---|---|
| `competitors` | `id`, `name`, `domain`, `countries`, `active` |
| `watched_pages` | `id`, `competitor_id`, `url`, `kind`, `schedule`, `radar_watch_id` |
| `changes` | `id`, `page_id`, `old_copy`, `new_copy`, `seen_on`, `kind`, `importance`, `label` |
| `price_points` | `competitor_id`, `plan`, `price`, `currency`, `period`, `limits`, `seen_on`, `source_url` |
| `benchmarks` | `feature`, `competitor_id`, `value`, `evidence_url`, `checked_on` |
| `battlecards` | `competitor_id`, `version`, `text`, `approved_on` |
| `suggestions` | `change_id`, `idea`, `effort`, `risk`, `your_choice` |

## Checks

Default level is G2. Hidden low-importance changes use G0.

| Checker | What it checks here |
|---|---|
| Validator | Currency, billing period and tax note are present. Before and after both exist. Dates are in order. |
| Verifier | The change is really in the saved copies and not caused by a regional or test version of the page |
| Citation checker | Link and saved copy open. Launch news has the company's own page, or two independent sources. |
| Critic | Is this old news? Is the importance too high? Is the motive only a guess? Is the battlecard fair to the rival? |

A price change is confirmed by a second visit before an alert is sent. This avoids alerts caused by page errors or short tests.

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP, custom | `hive-radar` | Watch planner | `watch_add`, `changes_since` |
| MCP | mcp-searxng | Product and SEO analysts | News and topic search |
| MCP | playwright-mcp | R3 for W4 | Pages that need a browser |
| MCP, custom | `hive-rag`, `hive-local`, `hive-gate` | Most agents | Memory, local models, checks |
| Skill | `kwp: sales/competitive-intelligence` | Product analyst, battlecard writer | Rival research steps |
| Skill | `kwp: marketing/competitive-brief` | Message analyst | Brief format |
| Skill | `mkt: competitor-profiling`, `mkt: competitors` | Watch planner, benchmark keeper | Profiles and comparison pages |
| Skill | `mkt: sales-enablement` | Battlecard writer | Sales material |
| Skill | `ali: competitive-teardown` | Product analyst | Feature comparison |
| Skill | `wsh: competitive-landscape` | Benchmark keeper | Market map |
| Skill, custom | `hive-competitors` | All | Connects the steps |
| Tool | changedetection.io | R3 | Change tracking |
| Tool | Crawl4AI | SEO analyst | Public page text |
| Custom code | `price_diff` | Price analyst | Exact table comparison |
| Custom code | `importance_score` | Noise filter | Explainable ranking |

Public ad libraries differ by platform, country and terms. Each one is checked before it is connected. Where no allowed automatic access exists, Hive gives you the link and you look yourself.

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Read public pages on schedule | A0 | Not needed |
| Save changes and update tables | A1 | Return to the earlier version |
| Update a battlecard draft | A1 | Earlier version is kept |
| Share a battlecard or report | A2 | None after sending |
| Change your own price or website | Not possible from this module | Not applicable |

## When things fail

| Problem | What happens |
|---|---|
| A page blocks automated reading | It is marked "check by hand", with a link |
| A page design changes completely | Price extraction stops, and you get one notice |
| Prices differ by country | Each country is saved as its own line |
| R3 is not running | W4 shows the time of the last check |
| Claude limit is reached | T2 writes a short alert, and the suggestion waits |
| Many changes at once | They are grouped into one alert per company |

## Tests before it goes live

1. In 20 saved page pairs, all real price changes are found.
2. At least 90% of layout-only changes create no alert.
3. Each alert opens both the old and the new copy.
4. A one-time page error does not create a price alert.
5. Your own price plans never appear in a free cloud request.
6. A claim without a source is removed from the battlecard.
7. A normal day without changes uses no Claude tokens.
