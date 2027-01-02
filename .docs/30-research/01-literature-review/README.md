# R1. Academic and Literature Review

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/01-literature-review](../../../modules/research/01-literature-review/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

You give this module a research question. It finds papers, removes the ones that do not fit, and reads the rest. You get a table that shows what each paper did and found, with every cell linked to the exact passage. It also points out what nobody seems to have studied yet.

## What it covers

| Part | What it does | Source |
|---|---|---|
| Paper retrieval | Searches arXiv, PubMed, bioRxiv and other sources, then merges duplicates | Your list |
| Screening studies | Includes or excludes each paper using your rules, and writes the reason | Your list |
| Method comparison | Puts methods, data, metrics and results side by side | Your list |
| Evidence matrices | Shows which papers support, weaken or do not address each claim | Your list |
| Structured literature tables | Fills a table with one row for each paper and a passage link in each cell | Your list |
| Spotting research gaps | Lists missing topics, data, methods and settings, with the evidence for each gap | Your list |
| Screening count | Keeps a PRISMA-style count: found, duplicates, screened, excluded, included | Added by me |
| Retraction check | Looks for retractions, corrections and newer versions | Added by me |
| Citation trail | Follows references forward and back from key papers | Added by me |
| Reference export | Saves a BibTeX file, and can add papers to Zotero | Added by me |
| Living review | Asks R3 to watch for new papers on the same question | Added by me |

## How it helps you

Example: you plan a follow-up to an earlier paper and ask, "How do small routers compare with large models for choosing an agent?"

1. R1 suggests search terms and rules. You adjust them.
2. It finds papers and shows why each one was kept or dropped.
3. It builds a table of router type, size, test data, accuracy and speed.
4. It reports that few of the included papers test routing on laptop hardware, and lists the papers it checked to say so.

Benefits:

- You can defend your review, because every choice has a written reason.
- You check a number by clicking it, not by searching a 20-page PDF.
- You can stop and continue later without losing your place.
- Most screening runs on local models, which saves your Claude limit.

## What you will see

The numbers are examples.

```text
+------------------------------------------------------------------+
| LITERATURE REVIEW   Question: small routers for agent selection   |
| [Protocol] [Screening] [Table] [Matrix] [Gaps] [Export]           |
+------------------------------------------------------------------+
| Found 214 > Duplicates 61 > Screened 153 > Full text 38 > Kept 24 |
+------------------+-----------+-----------+-----------+-----------+
| Paper            | Method    | Test data | Result    | Status    |
| Paper A, 2026    | Encoder[1]| Set X [2] | 91% [3]   | OK        |
| Paper B, 2025    | LLM   [1] | Set Y [2] | not stated| Corrected |
+------------------+-----------+-----------+-----------+-----------+
| NEEDS YOU: 7 papers where the two screeners disagree   [Review]   |
+------------------------------------------------------------------+
```

Clicking a number in brackets opens the passage in the paper.

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Phase 0 core | Jobs, RAG, gate and approvals | Not built |
| arxiv-mcp-server and paper-search-mcp | Paper search | Not installed |
| Docling | Turns PDFs into clean text and tables | Not installed |
| bge-m3 and a small local model | Search and first screening | bge-m3 not downloaded, a small model is installed |
| Claude | Planning, hard extractions, gap analysis | Ready |
| Full text access | Only open papers, or PDFs you add yourself | Depends on the paper |
| Zotero | Optional reference library | Not checked |

## How to configure it

```yaml
# config/modules/r1.yaml
enabled: true
engine: auto
gate: G2
schedule: manual
sources: [arxiv, pubmed, biorxiv]
years: { from: 2022, to: null }
languages: [en]
include_preprints: true        # marked clearly in every table
screening:
  double_screen: true          # two separate decisions for each paper
  unsure: ask_me               # or: keep
  max_papers: 300
table_columns: [aim, method, data, metric, result, limits]
citation_trail_depth: 1
retraction_check: true
export: [bibtex, xlsx]
living_review: false           # true creates a watch in R3
budget:
  claude_tokens_per_run: 80000
```

| You want | Change |
|---|---|
| Only peer-reviewed papers | `include_preprints: false` |
| A quick look, not a full review | `double_screen: false` and `max_papers: 50` |
| Different table columns | Edit `table_columns`, or say it in plain words |
| Alerts for new papers | `living_review: true` |
| Less Claude use | `engine: local`. Gaps and comparisons will be weaker. |

## What it will not do

- It will not get around paywalls. It lists the papers you need to fetch yourself.
- It is not a registered systematic review. For publication, a person must check the screening and extraction.
- It can miss papers that its sources do not cover. Each report names the sources and the search date.
- It does not prove that a gap is real. It says "not found in these sources".
- It does not write a paper in your name. It can prepare tables and notes for you.
- Retraction data can be late or incomplete.

## Questions for you

| Question | Default |
|---|---|
| Which fields do you read most? | AI agents, RAG and computer vision |
| Do you use Zotero or another reference manager? | No, export BibTeX only |
| Do you have library access through your university? | No, open papers only |
