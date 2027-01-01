# 06. RAG architecture

Status: in place in a simpler form. `tools/rag/rag.py` uses one SQLite file for each module, with exact-word search and bge-m3 search by meaning. The sharing table is enforced in code. Not included yet: LanceDB, the reranker, expiry, and reading PDF files directly.

## What RAG means here

RAG lets an agent look things up in your own saved material before it answers. Without it, a model relies on what it remembers, which can be old or wrong.

You asked for a separate RAG for each module, with sharing when needed. The design does exactly that.

## Separate by default, shared by permission

```mermaid
flowchart TB
    subgraph Private["One collection per module"]
        P2["p2 finance"]
        P3["p3 email"]
        P7["p7 hiring"]
        W3["w3 decisions"]
        R1["r1 papers"]
        OT["and 14 others"]
    end
    subgraph Shared["Shared collections"]
        PR["shared/profile: who you are"]
        KN["shared/knowledge: public facts and reports"]
        EN["shared/entities: people, companies, products"]
    end
    ACL{"Access rules in rag.yaml"}
    P2 --- ACL
    P3 --- ACL
    P7 --- ACL
    W3 --- ACL
    R1 --- ACL
    OT --- ACL
    ACL --- PR
    ACL --- KN
    ACL --- EN
```

- A module can always read its own collection.
- It can read another collection only if `rag.yaml` says so.
- Access is enforced in code before the search. An agent cannot talk its way past it.
- Finance and email are never shared as raw text. Other modules can receive only small facts, such as "renewal on 5 March".

## Storage choice

| Option | Good | Less good | Decision |
|---|---|---|---|
| LanceDB | Runs inside the app, no server, each collection is a folder you can copy | Fewer server features | **Chosen** |
| Qdrant | Strong search server, and you know it | One more service using RAM | Good upgrade if several devices share one store |
| sqlite-vec | Very light | Fewer search features | Backup choice |

One folder per module makes separation, backup and moving simple. It is Apache-2.0 licensed.

## Adding material

```mermaid
flowchart LR
    SRC["File, page, mail or note"] --> SC["Secret and malware scan"]
    SC --> PA["Convert to clean text with Docling"]
    PA --> TG["Tag: owner, date, privacy, trust"]
    TG --> DD["Remove exact and near duplicates"]
    DD --> CH["Split by headings"]
    CH --> CX["Add one line of context to each piece"]
    CX --> EM["bge-m3 embeddings on CPU"]
    EM --> DB[("LanceDB vectors and keyword index")]
    TG --> META[("SQLite source list")]
```

Starting values are pieces of about 500 tokens with a small overlap. Tables, code and meeting turns stay whole. We will tune this with real questions.

## Answering a question

```mermaid
sequenceDiagram
    participant A as Agent
    participant S as RAG service
    participant P as Access rules
    participant V as Vector search
    participant K as Keyword search
    participant R as Reranker

    A->>S: Question and module ID
    S->>P: Which collections are allowed?
    P-->>S: Allowed list
    S->>S: Rewrite the question if it is vague
    par Meaning
        S->>V: Top 30
    and Exact words
        S->>K: Top 30
    end
    V-->>S: Passages
    K-->>S: Passages
    S->>R: Merge and rerank
    R-->>S: Best 8
    S-->>A: Passages with source ID, date and trust level
    Note over A: If nothing is good enough, say so and do not guess
```

Searching by meaning and by exact words together matters for names, error codes, stock symbols and clause numbers, which meaning search alone can miss.

## Kinds of memory

| Kind | Example | Stored in |
|---|---|---|
| Documents | Papers, PDFs, pages | LanceDB |
| Facts | "Renewal on 5 March, ₹499" | SQLite tables |
| Entities | Company, person, product and their links | SQLite, linked by ID |
| Events | Decisions, sent emails, job runs | SQLite, append-only |
| Preferences | "Keep summaries under 10 lines" | Git-tracked YAML |

Exact facts such as money and dates go in tables. They are never recalled from vector search, because that can return something similar but wrong.

## Collections and sharing

| Collection | Main content | Also readable by |
|---|---|---|
| `p1` | Project notes, usage summaries | P5 |
| `p2` | Statements, subscriptions, goals | P1 and P5 get facts only |
| `p3` | Mail summaries, templates | P5, P7, W1 and W2 get facts only |
| `p4` | File index and tags | None |
| `p5` | Past briefings, interests | P6 |
| `p6` | Drafts, published work, style guide | P5 |
| `p7` | Jobs, applications, interview notes | P8 |
| `p8` | Guides, transcripts, codebooks | P7 |
| `p9` | Filings, research, paper trades | P5 gets facts only |
| `w1` | Agendas, transcripts, actions | W3, W5 |
| `w2` | Leads, companies, outreach | W1, W5 |
| `w3` | Decisions and reviews | W1, W5, W6, R4 |
| `w4` | Competitor changes, battlecards | W2, W5, W6. P5 only if you turn it on. |
| `w5` | Product status, offers, deployments | W1, W2 |
| `w6` | Legal, finance and architecture research | W3, W5 |
| `r1` | Papers and evidence tables | R2, R4, P6 |
| `r2` | Web sources and reports | R4, P6 |
| `r3` | Watched items and changes | P5, W4, P9, R4 |
| `r4` | Concept studies | W3 |
| `shared/profile` | Your public profile and preferences | P5, P6, P7, P8, W2 |
| `shared/knowledge` | Approved public findings | All |
| `shared/entities` | People, companies, products | P3, P7, W1, W2, W4, W5, R3 |

Work and Personal collections stay apart, with two exceptions listed above: P3 gives small facts such as meeting times to W1 and W2, and W2 can read your public profile. Research collections hold mostly public material, so both sides can use them. You can turn any of these off.

Modules that are not readers of `r3`, such as P7 and W2, still benefit from the shared watcher. R3 sends them the items that match their rules, and they store those items in their own collection.

## Keeping it clean

- Every passage has a date. Old passages rank lower, and news expires.
- Only results that pass the gate can enter `shared/knowledge`.
- Text written by a model is marked as such. It cannot be used as evidence for a new claim.
- Deleting a source deletes its passages and embeddings.
- Each collection records its embedding model. If the model changes, that collection is rebuilt.

## How we test it

Each module gets about 20 real questions with known answers. We measure whether the right passage appears in the top 8, and whether the answer stays true to it. Starting target: the right passage is found at least 85% of the time.

## Settings

```yaml
# config/rag.yaml
defaults:
  embedder: bge-m3
  chunk_tokens: 500
  top_k: 30
  rerank_to: 8
  min_score: 0.35        # below this, answer "not found"
collections:
  p7:
    privacy: private
    readers: [p7, p8]
    expire_days: 180
  r2:
    privacy: public
    readers: [r2, r4, p6]
    expire_days: 365
```
