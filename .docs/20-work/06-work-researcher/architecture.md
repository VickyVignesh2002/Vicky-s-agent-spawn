# W6. Work Researcher: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/06-work-researcher](../../../modules/work/06-work-researcher/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the simple view: [README.md](README.md). Shared parts are described in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [quality gate](../../00-foundation/04-quality-gate.md) and [RAG](../../00-foundation/06-rag-architecture.md).

Team pattern: **fan-out**. A planner chooses only the specialists that a question needs. Web search and page reading come from the shared research engine also used by R2, so W6 adds the work knowledge, rules and guardrails.

## Agent team

Questions about public information may use Claude or free cloud models. As soon as one of your own documents is included, the job becomes `work` and stays on T0 to T2 until your employer allows Claude.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Intake | Finds area, country, risk and missing details | T1 | None | Start research when the country is missing in a legal question |
| Planner | Chooses specialists and sub-questions | T5 or T2 | `hive-rag` | Search the web directly |
| Legal reader | Finds official text and explains it | T5 or T2 | Research engine | Say "this is legal" as a final ruling |
| Compliance mapper | Compares your situation with a rule set | T5 or T2 | `hive-rag` | Certify anything |
| Finance analyst | Reads statements and calculates ratios | T0 and T2 | Docling text, `finance_math` | Do maths without code |
| Market analyst | Size, buyers and trends | T3 or T5 | Research engine, W4 memory | Present one estimate as fact |
| Architecture analyst | Compares designs and vendors | T5 or T2 | Research engine, W3 memory | Choose for you |
| Document worker | Extracts, compares and summarises files | T0 and T2 | Docling, `local_run` | Change the original file |
| Theme coder | Groups comments and interviews into themes | T2 | `local_embed` | Show names in the report |
| Synthesizer | Combines answers and shows disagreement | T5 or T2 | None | Hide a gap |
| Guardrail agent | Sets risk level, limits and expert questions | T0 and T2 | None | Be switched off |
| Shared gate | Checks claims and sources | T0 to T6 | `hive-gate` | Edit the draft |

## Flow

```mermaid
flowchart TB
    Q["Work question"] --> IN["Intake"]
    IN --> MI{"Missing country, date or goal?"}
    MI -->|"yes"| AS["Ask you one or two questions"]
    AS --> IN
    MI -->|"no"| PV{"Includes your documents?"}
    PV -->|"yes"| LO["Local route"]
    PV -->|"no"| PU["Public route"]
    LO --> PL["Planner"]
    PU --> PL
    PL --> LE["Legal and compliance"]
    PL --> FI["Finance"]
    PL --> MK["Market"]
    PL --> AR["Architecture"]
    PL --> DO["Documents and themes"]
    LE --> SY["Synthesizer"]
    FI --> SY
    MK --> SY
    AR --> SY
    DO --> SY
    SY --> GR["Guardrail agent"]
    GR --> GA["Gate G2 or G3"]
    GA --> RE["Report with sources, unknowns and recheck date"]
    RE --> W3["Choice offered to W3"]
    RE --> RA["Rule watch offered to R3"]
```

## Sequence

```mermaid
sequenceDiagram
    actor You
    participant Core as hive-core
    participant Team as Research desk
    participant RAG as hive-rag
    participant Web as Research engine
    participant Gate as Quality gate
    participant R3 as R3 Radar

    You->>Core: Can we store camera recordings of workers?
    Core->>Team: Intake
    Team-->>You: Which country, and for what purpose?
    You-->>Team: Oman, safety
    Team->>RAG: Earlier research and decisions
    RAG-->>Team: One older report, date shown
    par Official text
        Team->>Web: Search official sources for Oman
    and Practical guidance
        Team->>Web: Search guidance from known bodies
    end
    Web-->>Team: Saved pages with dates
    Team->>Team: Combine and set the risk level
    Team->>Gate: Claims with country, date and quote
    Gate->>Gate: Second critic, because this is G3
    Gate-->>You: Report, unknowns, questions for a lawyer
    You->>Core: Watch this rule for changes
    Core->>R3: Add the official page
```

## Model pipeline

```mermaid
flowchart LR
    Q["Question"] --> T1["T1 area and risk"]
    T1 --> C{"Public or work?"}
    C -->|"public"| S1["T3 or T2 read pages"]
    C -->|"work"| S2["T0 and T2 read documents"]
    S1 --> P1["T5 combine"]
    S2 --> AL{"Claude allowed?"}
    AL -->|"yes"| P1
    AL -->|"no"| P2["T2 combine, labelled"]
    P1 --> N["T0 check numbers and dates"]
    P2 --> N
    N --> G{"Risk level"}
    G -->|"low or medium"| G2["Gate G2"]
    G -->|"high"| G3["Gate G3, T6 critic if allowed"]
```

| Step | First choice | Fallback |
|---|---|---|
| Intake | T1 | A short form |
| Read public pages | T3 | T2, then T4 |
| Read your documents | T2 | Smaller parts, more slowly |
| Finance maths | T0 | None. Code always does the maths. |
| Combine public research | T5 | Wait in the queue for legal topics, T2 for others |
| Combine work documents | T5 if allowed, else T2 | T2 with original clauses shown |
| High-risk critic | T6 if allowed | Local critic, and "not fully checked" on the report |

A legal or compliance answer made by a fallback model is never shown as complete. It carries a clear note.

## RAG

```mermaid
flowchart LR
    LA["Official texts, dated"] --> TG["Tag area, country, valid date"]
    DO["Your approved documents"] --> TG
    RP["Checked reports"] --> TG
    TG --> CH["Split by clause or heading"]
    CH --> EM["bge-m3 embeddings"]
    EM --> W6[("Collection w6")]
    W6 --> RD["Readers: W6, W3, W5"]
    W3[("w3 decisions")] --> ASK["W6 questions"]
    W4[("w4 competitors")] --> ASK
    KN[("shared/knowledge")] --> ASK
    W6 --> ASK
```

| Item | Value |
|---|---|
| Collection | `w6`, privacy class `work`. Official texts are tagged `public`. |
| Goes in | Laws and standards, approved documents, checked reports |
| Stays out | Copyrighted standards that you have no right to store, and client files without permission |
| Metadata | `area`, `country`, `issuer`, `clause`, `published_on`, `valid_from`, `checked_on`, `privacy` |
| Read by | W6, W3, W5 |
| Expiry | Legal text is checked again after 180 days. Market data expires after 365 days. |

Clause numbers and rule names need exact word search, so keyword search has a higher weight here.

## Data tables

| Table | Main fields |
|---|---|
| `research_questions` | `id`, `text`, `area`, `country`, `risk`, `privacy`, `asked_on` |
| `research_reports` | `id`, `question_id`, `summary`, `engine`, `gate_level`, `recheck_on` |
| `legal_claims` | `id`, `report_id`, `text`, `country`, `issuer`, `clause`, `published_on`, `valid_on`, `source_url`, `quote`, `label` |
| `compliance_items` | `rule_set`, `requirement`, `your_state`, `gap`, `evidence`, `owner` |
| `finance_figures` | `report_id`, `name`, `value`, `currency`, `period`, `source_page`, `formula` |
| `doc_comparisons` | `id`, `file_a`, `file_b`, `changes`, `importance` |
| `themes` | `id`, `report_id`, `theme`, `quote_ids`, `people_count` |

## Checks

Default level is G2. Legal, compliance and contract work uses G3. Simple document summaries use G1.

| Checker | What it checks here |
|---|---|
| Validator | Every legal claim has country, issuer, date and source. Figures have currency and period. Totals match. |
| Verifier | The clause says what the report claims, including "must", "may" and "should" |
| Citation checker | Official page opens, clause number exists, and no newer version replaced it, as far as can be found |
| Critic | Is this from another country? Is a guide treated as law? Is the newest change missing? Is the other side's view missing? Is the market number based on one vendor? |

### Guardrails used for every answer

| Risk | Example | What happens |
|---|---|---|
| Low | Summarise a public standard | Normal answer |
| Medium | Compare two vendors | Answer with assumptions and unknowns |
| High | Contract, labour, privacy, tax | G3, original clause shown, questions for a professional |
| Not allowed | Hide a violation, avoid a legal duty | Refused, with a safe alternative if one exists |

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP | mcp-searxng | Research engine | Search |
| MCP, custom | `hive-rag`, `hive-local`, `hive-gate` | Most agents | Memory, local models, checks |
| MCP, custom | `hive-radar` | Planner | Watch a rule after the report |
| Skill | `kwp: legal/review-contract` | Legal reader | Contract review steps |
| Skill | `kwp: legal/compliance-check`, `kwp: legal/legal-risk-assessment` | Compliance mapper, guardrail agent | Gaps and risk |
| Skill | `ali: gdpr-dsgvo-expert`, `ali: eu-ai-act-specialist` | Compliance mapper | Only when that rule set applies |
| Skill | `kwp: finance/financial-statements` | Finance analyst | Statement structure |
| Skill | `kwp: engineering/system-design` | Architecture analyst | Design comparison |
| Skill | `wsh: market-sizing-analysis` | Market analyst | Market size methods |
| Skill | `ali: dossier` | Synthesizer | Report structure |
| Skill, custom | `hive-work-research` | All | Connects areas and guardrails |
| Tool | Docling | Document worker | PDF and Word to text with page numbers |
| Tool | Crawl4AI | Research engine | Public page text |
| Custom code | `legal_claim_rules` | Validator | Rejects claims without country, date and source |
| Custom code | `finance_math` | Finance analyst | Exact calculations |
| Custom code | `doc_diff` | Document worker | Compares two versions |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Search and read public sources | A0 | Not needed |
| Read a document you selected | A0 | Not needed |
| Save a report | A1 | Delete or restore |
| Add a rule to the watch list | A1 | Remove it |
| Share a report | A2 | None after sending |
| Send a document to another person | A2 | None after sending |
| Sign or accept terms | Not possible from this module | Not applicable |

## When things fail

| Problem | What happens |
|---|---|
| No official source is found | The claim is marked unverified, and the gap is shown first |
| The source is only in another language | Original and translation are shown together |
| Two official texts disagree | Both are shown with dates, and the risk level goes up |
| A document is scanned badly | Unclear pages are listed for you |
| Claude limit is reached | Legal work waits. Other areas use T2 with a label. |
| A file contains hidden instructions | They are treated as text and have no effect |

## Tests before it goes live

1. A legal claim without country, date or source is always rejected.
2. In 10 planted reports with one fake clause each, all fakes are found.
3. "May" is not changed to "must" in 20 sample clauses.
4. Finance ratios match a hand-made calculation.
5. A work document never appears in a cloud request while the employer setting is off.
6. Two contract versions with 15 known changes show all 15.
7. A legal question without a country leads to a question, not an answer.
8. Every high-risk report includes unknowns and questions for a professional.
