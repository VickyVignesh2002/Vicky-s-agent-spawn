# R1. Academic and Literature Review: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/01-literature-review](../../../modules/research/01-literature-review/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: proposal. The simple version is in [README.md](README.md). Shared parts are described in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [quality gate](../../00-foundation/04-quality-gate.md) and [RAG](../../00-foundation/06-rag-architecture.md).

## Agent team

Pattern: pipeline, with fan-out for reading papers.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Protocol planner | Turns the question into search terms, rules and table columns | T5 | `rag_search` | Start the search before you accept the protocol |
| Paper finder | Runs searches and follows citations | T0, T1 for query variants | arxiv-mcp-server, paper-search-mcp | Judge quality |
| Deduplicator | Merges versions by DOI, arXiv ID and title | T0 | SQLite | Delete a record. It only links them. |
| Screener A | Decides from title and abstract | T1 | None | See screener B's answer |
| Screener B | Makes the same decision separately | T2 | None | See screener A's answer |
| Extractor | Fills one table row from one paper | T2, T4 if unsure | `rag_search` on that paper only | Fill a cell without a passage |
| Method comparer | Groups methods and checks if results are comparable | T5 | Evidence table | Rank results from different tests as if equal |
| Gap finder | Looks for empty areas in the matrix | T5, T6 on request | Evidence table, paper search | Claim a gap without a second search |
| Retraction checker | Looks up status and newer versions | T0 | DOI and publisher records | Remove a paper on its own |
| Synthesizer | Writes the summary from the table | T5 | Evidence table | Add facts that are not in the table |

The validator, verifier, citation checker and critic come from the shared gate.

## Flow

```mermaid
flowchart TB
    Q["Research question"] --> PR["Protocol: terms, rules, columns"]
    PR --> OK{"You accept the protocol?"}
    OK -->|"change"| PR
    OK -->|"yes"| SE["Search all sources"]
    SE --> DE["Merge duplicates"]
    DE --> SA["Screener A"]
    DE --> SB["Screener B"]
    SA --> AG{"Same decision?"}
    SB --> AG
    AG -->|"no"| YOU["You decide"]
    AG -->|"exclude"| EX["Save reason and count"]
    AG -->|"include"| FT{"Full text available?"}
    YOU --> EX
    YOU --> FT
    FT -->|"no"| LIST["List for you to fetch"]
    FT -->|"yes"| RD["Read and fill table row"]
    RD --> RT["Retraction and version check"]
    RT --> MX["Evidence matrix"]
    MX --> CM["Compare methods"]
    MX --> GP["Find gaps"]
    CM --> SY["Summary"]
    GP --> SY
    SY --> GA["Gate G2"]
    GA --> OUT["Report, table, BibTeX"]
```

## Sequence

```mermaid
sequenceDiagram
    actor You
    participant P as Protocol planner
    participant F as Paper finder
    participant S as Screeners
    participant E as Extractor
    participant G as Gap finder
    participant Q as Quality gate

    You->>P: Research question
    P-->>You: Terms, inclusion rules, columns
    You->>P: Accept or edit
    P->>F: Frozen protocol, version 1
    F->>F: Search, log query and date, merge duplicates
    F->>S: Titles and abstracts
    S->>S: Two separate decisions with reasons
    S-->>You: Only the disagreements
    You->>S: Your decisions
    S->>E: Included papers
    loop Each paper
        E->>E: Fill cells, each with a passage ID
    end
    E->>G: Evidence table
    G->>F: Second search for each possible gap
    F-->>G: New papers, or none found
    G->>Q: Table, comparison and gaps
    Q->>Q: Check passages, numbers and retractions
    Q-->>You: Report with counts and labels
```

If you change the protocol later, it becomes version 2, and earlier papers are screened again. The count then shows both versions.

## Model pipeline

```mermaid
flowchart LR
    A["Question"] --> B["T5 protocol"]
    B --> C["T0 search and merge"]
    C --> D["T1 and T2 screening"]
    D --> E["T2 extraction"]
    E --> F{"Passage found and value valid?"}
    F -->|"no"| G["T4 reads the same section"]
    F -->|"yes"| H["T0 matrix"]
    G --> H
    H --> I["T5 comparison, gaps, summary"]
    I --> J["Gate"]
```

| Step | First engine | Fallback | If the fallback is used |
|---|---|---|---|
| Protocol | Claude Sonnet | T2 with a fixed form | You review each rule |
| Screening | T1 and T2 | T3, if the papers are public | No change in rules |
| Extraction | T2 | T4, then leave the cell as "not extracted" | The cell is labelled |
| Comparison and gaps | Claude Sonnet | Wait for the limit to reset | A rough T2 draft can be shown, marked as draft |
| Status checks | Code | None needed | Marked "not checked" if offline |

Unpublished papers you add yourself are `private`, so they never go to T3.

## RAG

```mermaid
flowchart LR
    PDF["Paper PDF or source"] --> DO["Docling: text, tables, captions"]
    DO --> SEC["Split by section, tables kept whole"]
    SEC --> EMB["bge-m3"]
    EMB --> R1[("Collection r1")]
    R1 --> X["Extractor: one paper only"]
    R1 --> Y["Gap finder: all papers in the review"]
    R1 --> Z["Readers: R2, R4, P6"]
```

| Item | Choice |
|---|---|
| Collection | `r1`, privacy `public`, except papers you mark `private` |
| Content | Included papers, and abstracts of screened papers |
| Metadata | `paper_id`, `doi`, `version`, `section`, `page`, `year`, `peer_reviewed`, `status`, `review_id` |
| Readers | R1, R2, R4 and P6 |
| Private papers | Hidden from other modules |
| Expiry | None. Status is checked again when a paper is reused. |

## Data tables

| Table | Key fields |
|---|---|
| `reviews` | `review_id`, `question`, `protocol_version`, `created_at` |
| `searches` | `review_id`, `source`, `query`, `run_at`, `hits` |
| `papers` | `paper_id`, `doi`, `title`, `year`, `duplicate_of`, `status`, `status_checked_at` |
| `screenings` | `paper_id`, `stage`, `screener`, `decision`, `reason_code`, `note` |
| `cells` | `paper_id`, `column`, `value`, `unit`, `passage_id`, `label` |
| `matrix` | `claim_id`, `paper_id`, `stance`, `strength`, `passage_id` |
| `gaps` | `gap_id`, `type`, `statement`, `check_query`, `papers_checked` |

The PRISMA-style count is calculated from `searches`, `papers` and `screenings`. No model writes those numbers.

## Checks

Default level: G2.

| Checker | Rules for this module |
|---|---|
| Validator | Counts add up. Every excluded paper has a reason code. Every filled cell has a `passage_id`. Units are present for numbers. |
| Verifier | The number in the cell matches the number in the passage, for the same test and setting. |
| Citation checker | DOI or arXiv ID resolves, title and year match, retraction and version status are saved. |
| Critic | Are results from different tests being compared? Is a preprint treated as settled? Do the search terms favour one view? Is a gap only a search failure? |

An empty cell says "not stated" when the paper was read and the value was absent. It says "not extracted" when reading failed. These are different and are never mixed.

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP | arxiv-mcp-server | Paper finder | arXiv search and paper text |
| MCP | paper-search-mcp | Paper finder | PubMed, bioRxiv and other sources |
| MCP | Hugging Face connector | Paper finder | Papers linked to models |
| MCP | mcp-searxng | Paper finder | Finding open copies of a paper |
| MCP | `hive-rag`, `hive-local`, `hive-gate` | All agents | Memory, local models, checks |
| Skill | `sci: literature-review` | Planner, synthesizer | Review method |
| Skill | `sci: paper-lookup` | Paper finder | Paper search |
| Skill | `sci: citation-management`, `sci: pyzotero` | Export | References and Zotero |
| Skill | `sci: scientific-critical-thinking`, `sci: peer-review` | Critic | Study quality questions |
| Skill | `ali: litreview` | Planner | Search ideas |
| Skill | `local: research-paper-expert` | You, when writing | Help with academic writing |
| Custom skill | `hive-literature` | All agents | Order of steps, reason codes, table format |
| Tool | Docling | Ingest | PDF to text and tables |

The retraction source will be chosen and checked at build time. I have not confirmed one yet.

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Search and read open papers | A0 | Not needed |
| Save papers, decisions and tables | A1 | Restore the earlier version |
| Add items to your Zotero library | A1 | Remove that batch |
| Create a watch in R3 | A1 | Delete the watch |
| Email an author for a paper | A2, draft only | Not possible after sending |

## When things fail

| Problem | What happens |
|---|---|
| A source is down | The search continues, and the report names the missing source |
| PDF cannot be read | Listed for you with the reason. It is not counted as read. |
| Screeners disagree | You decide. Nothing is dropped silently. |
| Too many results | Shows the count and suggests narrower rules before reading |
| A paper is retracted | It stays visible with a warning and is removed from the conclusions |
| Claude limit reached | Screening and extraction continue locally. The summary waits. |

## Tests before it goes live

1. A review with a known paper list finds at least 90% of those papers that its sources hold.
2. Ten planted wrong numbers in the table are caught by the verifier.
3. A planted fake DOI is caught.
4. A known retracted paper is flagged.
5. The screening count matches a count done by hand.
6. Every filled cell opens the correct passage in a sample of 50.
7. The module resumes after a restart without screening papers twice.
