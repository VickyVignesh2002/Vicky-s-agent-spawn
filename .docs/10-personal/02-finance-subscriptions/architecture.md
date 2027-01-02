# P2. Personal finance and subscriptions: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/02-finance-subscriptions](../../../modules/personal/02-finance-subscriptions/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Simple version: [README.md](README.md). Shared parts: [security](../../00-foundation/10-security-privacy-approvals.md), [RAG](../../00-foundation/06-rag-architecture.md).

The main rule: **money facts live in tables, and code does all arithmetic.** A model may label a payment or explain a trend. It never adds up amounts.

## Agent team

Pattern: pipeline for imports, fan-out for recommendations.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Importer | Reads CSV and PDF statements, removes account numbers | T0, Docling for PDF | `import_statement` | Send data out |
| Categorizer | Labels payments. Rules first, model second. | T0, then T1 | `local_run` | Change an amount |
| Subscription detective | Finds repeating payments and trials | T0 | SQLite, receipt facts from P3 | Cancel |
| Normalizer | Converts every price to one monthly cost | T0 | Exchange rate table | Guess a missing billing period |
| Cash-flow analyst | Cash flow, savings rate, forecast | T0, T1 for wording | SQLite | Move money |
| Goal and net worth tracker | Progress and dates | T0 | SQLite | Recommend an investment |
| App and plan scout | Finds alternatives and current prices | T3 or T4 | `mcp-searxng`, Crawl4AI | See your statements |
| Fit analyst | Matches needs with plans: keep, change or cancel | T2, or T5 if allowed | Usage facts, scout results | Buy or cancel |
| Renewal watcher | Sends reminders | T0 | `list_renewals` | Pay |

The scout sees only a public question, such as "storage plans above 200 GB". It never receives your name, amounts or bank.

## Flow

```mermaid
flowchart TB
    ST["Statement CSV or PDF"] --> IM["Importer"]
    IM --> BA{"Balances match?"}
    BA -->|"no"| FX["Show you the missing or unclear rows"]
    FX --> IM
    BA -->|"yes"| TX[("Transactions")]
    TX --> CA["Categorizer"]
    EM["Receipt facts from P3"] --> SD["Subscription detective"]
    CA --> SD
    SD --> NO["Normalizer"]
    NO --> SU[("Subscriptions")]
    SU --> RW["Renewal watcher"]
    SU --> FA["Fit analyst"]
    US["Usage facts: P1 and your answers"] --> FA
    SC["App and plan scout"] --> FA
    TX --> CF["Cash-flow analyst"]
    TX --> GO["Goal and net worth tracker"]
    FA --> GT["Gate"]
    CF --> GT
    GO --> GT
    GT --> UI["Money page"]
    RW --> UI
    RW --> P5["Short facts to P1 and P5"]
```

## Sequence

Finding an overlap and recommending a change.

```mermaid
sequenceDiagram
    actor You
    participant IM as Importer
    participant SD as Subscription detective
    participant NO as Normalizer
    participant SC as Plan scout
    participant FA as Fit analyst
    participant GT as Gate
    participant Q as Approval queue

    You->>IM: Drop a statement in the folder
    IM->>IM: Check opening, closing and row totals
    IM->>SD: Clean transactions
    SD->>SD: Find repeats by payee, gap and amount
    SD->>NO: Two storage plans found
    NO->>NO: Convert both to monthly INR
    SD->>You: Ask how much storage you really use
    You-->>FA: About 120 GB
    FA->>SC: Public question without personal data
    SC-->>FA: Plans with price, source and date
    FA->>GT: Keep one, drop one, with the sums
    GT->>GT: Recalculate sums and open the price pages
    GT->>Q: Recommendation and cancellation draft
    Q-->>You: Show saving, risk and steps
    You->>Q: Accept the recommendation
    Note over You,Q: You cancel on the provider's page. Hive marks it for checking next month.
```

## Normalization

```text
monthly_cost = price x periods_per_year / 12 x exchange_rate

weekly      periods_per_year = 52
monthly     periods_per_year = 12
quarterly   periods_per_year = 4
yearly      periods_per_year = 1
```

- The exchange rate used and its date are stored with each result.
- Taxes and card fees are included when the statement shows them.
- Money is stored in the smallest unit, as whole numbers: paise for INR (100 to a rupee) and baisa for OMR (1,000 to a rial). This avoids rounding errors.

## How a plan is scored

| Factor | Question |
|---|---|
| Need | Does it do the jobs you listed? |
| Use | How often did you use it in the last 45 days? |
| Cost | What is the normalized monthly cost? |
| Overlap | Does something you already pay for do this? |
| Exit | How hard is it to export data and leave? |
| Privacy | What happens to your data? |
| Open option | Is there a free or open-source choice that is good enough? |

The page shows each factor, not only one final score. You can change the weights.

## Model pipeline

```mermaid
flowchart LR
    TX["Payment row"] --> RU{"Known payee rule?"}
    RU -->|"yes"| DONE["Label saved"]
    RU -->|"no"| T1["T1 local model"]
    T1 --> SURE{"Confident?"}
    SURE -->|"yes"| DONE
    SURE -->|"no"| ASK["Ask you once"]
    ASK --> NEW["New rule saved"]
    NEW --> DONE
    PUB["Public price research"] --> T3["T3 free cloud or T4 Claude"]
    T3 --> CMP["Fit analyst T2 or T5"]
```

| Step | Preferred | Fallback |
|---|---|---|
| Import, totals, renewals | T0 | None needed |
| Labels | Rules, then T1 | Ask you |
| Public price research | T3 | T4, or wait |
| Recommendation text | T2 | T5 with amounts only, no account data |

After a few months, most labels come from rules, so model use goes down.

## RAG

Collection `p2`. It holds text, not amounts.

```mermaid
flowchart LR
    A["Plan terms and cancellation rules"] --> E["Clean, split, bge-m3"]
    B["Your notes and goals"] --> E
    E --> P2[("Collection p2")]
    P2 --> FA["Fit analyst"]
    T[("SQLite money tables")] --> FA
    T --> F["Small facts only"]
    F --> P1["P1 and P5"]
```

| Item | Value |
|---|---|
| Content | Plan terms, cancellation steps, goal notes |
| Not stored | Raw statements, account numbers, card numbers |
| Metadata | `provider`, `plan`, `source_url`, `checked_on`, `country` |
| Readers | P2. P1 and P5 get facts through `list_renewals` and totals. |
| Expiry | Prices and terms 30 days, notes never |

## Data tables

| Table | Main fields |
|---|---|
| `accounts` | `id`, `nickname`, `type`, `currency`, `country`, `last_balance` |
| `transactions` | `id`, `account_id`, `date`, `amount_minor`, `currency`, `payee`, `category`, `label_source`, `import_id` |
| `subscriptions` | `id`, `name`, `price_minor`, `currency`, `period`, `next_renewal`, `state`, `last_used`, `monthly_minor`, `rate_id` |
| `exchange_rates` | `id`, `date`, `from`, `to`, `rate`, `source` |
| `goals` | `id`, `name`, `target_minor`, `by_date`, `saved_minor` |
| `net_worth` | `date`, `assets_minor`, `debts_minor`, `currency` |
| `recommendations` | `id`, `subscription_id`, `advice`, `saving_minor`, `evidence`, `your_choice` |

Account numbers keep only the last two digits. Full statement files stay in your import folder.

## Checks

Default level: G1. Recommendations with public prices use G2.

| Checker | What it checks here |
|---|---|
| Validator | Opening balance plus rows equals closing balance. No duplicate rows. Normalized costs can be recalculated. Currency is always present. |
| Verifier | Plan limits and prices match the saved page |
| Citation checker | Each price has a working link and a check date |
| Critic | Is the cheaper plan missing a feature you use? Is there a cancellation fee? Is the data too short to judge? |

If balances do not match, no report is made from that statement.

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Custom MCP | `hive-finance` | All money agents | `import_statement`, `list_renewals`, `net_worth` |
| Custom MCP | `hive-local` | Categorizer, analysts | Local models |
| Custom MCP | `hive-rag` | Fit analyst | Terms and notes |
| MCP | `mcp-searxng` | Scout | Public search |
| Skill | `kwp: small-business/cash-flow-snapshot` | Cash-flow analyst | Report format |
| Skill | `kwp: finance/reconciliation` | Importer | Matching statements |
| Skill | `kwp: finance/variance-analysis` | Cash-flow analyst | Explaining changes |
| Skill | `ant: xlsx`, `ant: pdf` | Importer | Reading and exporting files |
| Custom skill | `hive-finance` | All agents here | Ask money questions from Claude Code or Codex |
| Tool | Docling, Crawl4AI | Importer, scout | PDF tables, public pages |
| Optional tool | Actual Budget, Wallos | Ledger | Full budget or subscription screen |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Import and label | A1 | Remove the whole import |
| Send a renewal alert to you | A0 | Not needed |
| Save a cancellation draft | A1 | Delete the draft |
| Send a cancellation email | A2 | None after sending |
| Pay, transfer, buy or cancel | Not available | You do this yourself |

## When things fail

| Problem | What happens |
|---|---|
| PDF layout is unknown | You map the columns once, and the mapping is saved |
| Scanned statement | Text recognition runs, and each unclear number is shown to you |
| No exchange rate today | The last rate is used and its date is shown |
| Price page is blocked | The result says "price not checked" |
| A payment repeats but is not a subscription | You mark it, and the rule is saved |

## Tests before it goes live

1. Three real statements match their closing balance exactly.
2. Importing one file twice creates no duplicate rows.
3. Weekly, yearly and OMR test prices convert correctly.
4. All subscriptions on your own written list are found.
5. A planted double charge is flagged.
6. No account number appears in logs, RAG or any model request.
7. A reminder arrives on the 14, 7 and 1 day marks.
8. Everything except price research works offline.
