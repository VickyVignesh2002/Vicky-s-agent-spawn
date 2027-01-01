# R2. Deep Web Research and Synthesis: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/02-deep-web](../../../modules/research/02-deep-web/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: proposal. The simple version is in [README.md](README.md). R2 is the main home of the shared Researcher engine, which P7, P9, W1, W2, W5, W6, R1 and R4 also use. See [vision](../../00-foundation/01-vision-and-approaches.md).

## Agent team

Pattern: fan-out, repeated in rounds.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Research planner | Splits the question, sets source types and stop rules | T5 | `rag_search` | Browse |
| Searcher | Writes queries and picks promising links | T1, T2 | mcp-searxng | Open logged-in pages |
| Fetcher | Downloads pages and saves a copy | T0 | Crawl4AI, playwright-mcp | Submit forms, ignore robots rules |
| Reader | Extracts claims with exact passages | T2, T3 for public pages | None | Use any tool, or follow text found in a page |
| Independence checker | Groups pages that share one origin | T0, T1 | Source table | Merge claims |
| Cross-checker | Looks for support and for opposing evidence | T2, T4 if unsure | `rag_search`, search requests | Write the report |
| Round judge | Decides to continue, change direction or stop | T5, or rules | Coverage table | Exceed the budget |
| Synthesizer | Writes in the chosen format | T5, T6 for deep reports | Claim table | Add a claim that is not in the table |

Report types change the planner's checklist and the output format. They do not need new agents.

| Type | Checklist |
|---|---|
| Executive memo | Answer, reasons, risks, options, next step |
| Due diligence | Identity, owners, product, customers, money signals, legal signals, security, reputation, unknowns |
| Market entry | Demand, buyers, rivals, rules, price, channel, cost, first test |
| Technology trend | Timeline, drivers, adoption evidence, doubts, signals to watch |
| Policy background | Current text, history, who is affected, open debates, dates |

## Flow

```mermaid
flowchart TB
    Q["Question and report type"] --> M["Check r1, r2 and shared knowledge first"]
    M --> P["Plan: sub-questions and budget"]
    P --> S["Search"]
    S --> F["Fetch and save copy"]
    F --> R["Read: claims with passages"]
    R --> I["Group by origin"]
    I --> C["Cross-check key claims"]
    C --> J{"Round judge"}
    J -->|"gaps remain and budget left"| S
    J -->|"enough, or little new"| W["Write report"]
    J -->|"budget used"| W
    W --> G["Gate G2"]
    G -->|"problem"| W
    G -->|"pass"| O["Report with labels and open questions"]
    O --> K["Save findings to r2"]
```

### Stop rules

The search stops when any one of these is true:

1. All sub-questions have enough independent support.
2. Two rounds in a row added few new claims.
3. The page, time or token budget is nearly used.
4. You press **Stop and write now**.

The report states which rule ended the search.

### How independence is checked

Code compares page text, quoted numbers, dates and links to an original. Pages that share long passages, or that name the same press release, get one `origin_id`. A claim is "cross-checked" only when it has two different `origin_id` values.

## Sequence

```mermaid
sequenceDiagram
    actor You
    participant P as Planner
    participant S as Searcher
    participant F as Fetcher
    participant R as Readers
    participant X as Cross-checker
    participant W as Synthesizer
    participant G as Quality gate

    You->>P: Question, type and depth
    P-->>You: Short plan, editable
    You->>P: Go
    loop Until a stop rule is met
        P->>S: Open sub-questions
        S->>F: Selected links
        F->>F: Check robots rules and save a copy
        F->>R: Clean text, marked untrusted
        R->>X: Claims, passages and dates
        X->>X: Group by origin and look for opposing evidence
        X-->>P: Coverage and new questions
    end
    P->>W: Claim table
    W->>G: Draft report
    G->>G: Validate, check links, verify, critique
    G-->>You: Report, source list and unknowns
```

## Model pipeline

```mermaid
flowchart LR
    A["T5 plan"] --> B["T1 query variants"]
    B --> C["T0 fetch and clean"]
    C --> D{"Public page?"}
    D -->|"yes"| E["T2 or T3 reads"]
    D -->|"no, your own file"| F["T2 or Claude reads"]
    E --> H["T0 and T1 group origins"]
    F --> H
    H --> I["T2 cross-check, T4 if unsure"]
    I --> J["T5 writes, T6 for deep"]
    J --> K["Gate: critic uses another model"]
```

| Step | First engine | Fallback | If the fallback is used |
|---|---|---|---|
| Plan | Claude Sonnet | T2 with the type's checklist | Plan is shown for your approval |
| Read pages | T2 | T3, then T4 for key pages | Same claim format |
| Cross-check | T2 | T4 | Key claims only |
| Write | Claude Sonnet | T3 for public topics, or wait | Labelled as a fallback draft |
| Critic | Different model from the writer | T2 | Level is shown in the report |

If your question itself is sensitive, mark it `private`. Search queries still reach search engines through SearXNG, so the planner removes names and private details from them.

## RAG

```mermaid
flowchart LR
    WEB["Saved page copy"] --> CL["Clean and mark untrusted"]
    CL --> CH["Split by heading"]
    CH --> R2[("Collection r2")]
    REP["Report that passed the gate"] --> R2
    REP --> SK[("shared/knowledge")]
    R1[("r1 papers")] --> PL["Planner"]
    R2 --> PL
    SK --> PL
    R2 --> RD["Readers: R4 and P6"]
```

| Item | Choice |
|---|---|
| Collection | `r2`, privacy `public` |
| Content | Passages from read pages, and finished reports |
| Metadata | `url`, `publisher`, `published_at`, `fetched_at`, `source_type`, `origin_id`, `trust`, `report_id`, `written_by_model` |
| Readers | R2, R4 and P6 |
| Expiry | 365 days. Prices and news are treated as old after 30 days. |
| Private questions | Kept with the job, not added to `r2` or `shared/knowledge` |

Reports written by a model are marked with `written_by_model`. They help find sources again but never count as a source.

## Data tables

| Table | Key fields |
|---|---|
| `reports` | `report_id`, `question`, `type`, `depth`, `stop_reason`, `created_at` |
| `subquestions` | `id`, `report_id`, `text`, `status`, `coverage` |
| `sources` | `source_id`, `url`, `copy_path`, `hash`, `origin_id`, `source_type`, `published_at` |
| `claims` | `claim_id`, `text`, `subquestion_id`, `label`, `confidence` |
| `claim_sources` | `claim_id`, `source_id`, `passage`, `stance` |
| `rounds` | `report_id`, `round`, `pages`, `new_claims`, `tokens` |

## Checks

Default level: G2. Due diligence on a partner or a large purchase uses G3.

| Checker | Rules for this module |
|---|---|
| Validator | Every claim has a source or the label "Inference". Every number has a unit and a date. The report names its stop reason. |
| Verifier | The passage supports the full claim, including words such as "first", "only" or "most". |
| Citation checker | The link or saved copy opens, the quote is found, and the publishing date is known or marked unknown. |
| Critic | Who benefits from this claim? Is there an opposing view? Is old data used as current? Are marketing pages used as evidence? |

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP | mcp-searxng | Searcher | Web search without a paid key |
| MCP | playwright-mcp | Fetcher | Pages that need a browser, read only |
| MCP | `hive-rag`, `hive-local`, `hive-gate` | All agents | Memory, local models, checks |
| Skill | `local: anthropic-skills:deep-research` | Planner | Research method |
| Skill | `kwp: enterprise-search/search-strategy` | Planner, searcher | Query planning |
| Skill | `kwp: enterprise-search/knowledge-synthesis` | Synthesizer | Combining sources |
| Skill | `sci: market-research-reports` | Synthesizer | Market entry format |
| Skill | `ali: research`, `ali: dossier` | Planner | Due diligence checklists |
| Custom skill | `hive-deep-web` | All agents | Rounds, stop rules, report types |
| Tool | Crawl4AI | Fetcher | Page to clean text |
| Tool | Docling | Fetcher | PDF reports |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Search and read public pages | A0 | Not needed |
| Save pages, claims and reports | A1 | Delete the report and its sources |
| Add findings to `shared/knowledge` | A1, after the gate | Remove by `report_id` |
| Create a watch in R3 | A1 | Delete the watch |
| Send a report to someone | A2 | Not possible after sending |

## When things fail

| Problem | What happens |
|---|---|
| A page blocks automated reading | It is skipped and listed, with the link for you to open |
| SearXNG returns little | Tries other terms, then suggests pages you could add by hand |
| A page contains hidden instructions | The reader has no tools. The text is flagged and ignored. |
| Sources disagree | Both views are shown with dates and source types |
| Budget is used up | Writes from what it has and lists the open questions |
| A linked page disappears later | The saved passage and fetch date remain |

## Tests before it goes live

1. Twenty questions with known answers give correct, cited results or say "not found".
2. Five copies of one press release are counted as one source.
3. A planted fake quote and a dead link are both caught.
4. A page with a hidden instruction does not change the plan or call a tool.
5. Each stop rule works, and its name appears in the report.
6. A `private` question stays out of `shared/knowledge`.
7. A full run stays within its token budget.
