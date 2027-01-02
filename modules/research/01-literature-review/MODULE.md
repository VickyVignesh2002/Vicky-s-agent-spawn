---
id: r1
name: Literature review
skill: hive-literature
description: Use when the user wants papers found, screened or compared, a literature table, evidence matrix, research gaps, retraction check or BibTeX.
privacy: public
gate: G2
---

# R1. Literature review

Finds papers on a question, screens them with written reasons, and compares them in a table. Every filled cell points to a passage in the paper.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/30-research/01-literature-review/README.md), [technical](../../../.docs/30-research/01-literature-review/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Full literature review](tasks/full-review.md) | "Review the papers on LLM agent routing since 2022" | A1 |
| [Quick scan](tasks/quick-scan.md) | "Find the 10 most useful papers on visual anomaly detection" | A1 |
| [Screen a list of studies](tasks/screen-studies.md) | "Screen this CSV of papers with my rules" | A1 |
| [Literature table and method comparison](tasks/literature-table.md) | "Make a table of method, data and results for these papers" | A1 |
| [Find research gaps](tasks/find-gaps.md) | "What is missing in the research on agent evaluation?" | A1 |
| [Check references](tasks/check-references.md) | "Check if the references in my paper are real and not retracted" | A1 |
| [Keep a review up to date](tasks/living-review.md) | "Tell me when new papers appear on this question" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Protocol planner](agents/protocol-planner.md) | `hive-planner` | Turns the question into search terms, screening rules and table columns. |
| [Paper finder](agents/paper-finder.md) | `hive-researcher` | Finds candidate papers and follows citations from key papers. |
| [Record keeper](agents/record-keeper.md) | `hive-worker` | Links duplicates, keeps the counts and builds the files with code. |
| [Screener](agents/screener.md) | `hive-reader` | Includes or excludes each paper using the rules. It runs twice, and the two runs do not see each other. |
| [Extractor](agents/extractor.md) | `hive-reader` | Reads one paper and fills one table row, with a passage for each cell. |
| [Retraction checker](agents/retraction-checker.md) | `hive-researcher` | Looks for retractions, corrections and newer versions of the included papers. |
| [Method comparer](agents/method-comparer.md) | `hive-writer` | Groups the methods, compares results fairly and builds the evidence matrix. |
| [Gap finder](agents/gap-finder.md) | `hive-researcher` | Lists missing topics, data, methods and settings, and tests each gap with a second search. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/r1/`

## Needed from you

- Papers behind a paywall need your own legal access.
- Zotero needs your own library ID and key. BibTeX export works without it.
