# Full literature review

Module: R1 Literature review. Highest action level: `A1`.

Say: "Review the papers on LLM agent routing since 2022"

## Needs

- A research question
- Your OK on the protocol

## Steps

1. main: search old reviews with tools/rag/rag.py search --module r1.
2. protocol-planner: write the protocol.
3. you: accept or change the protocol.
4. paper-finder: collect candidates.
5. record-keeper: save, link duplicates and start the counts.
6. screener: run two separate times on the same batches.
7. record-keeper: compare both runs, list disagreements and update the counts.
8. you: decide the unsure papers, if screening.unsure is ask_me.
9. record-keeper: download open copies of the included papers.
10. extractor: fill one row for each paper, in parallel batches of three.
11. retraction-checker: check the included papers.
12. method-comparer: write the comparison, matrix and summary.
13. gap-finder: test the possible gaps.
14. gate: G2

## Output

workspace/r1/<review>/review.md, table.csv, matrix.csv, counts.csv and references.bib.

## Done when

- The counts add up from found to included
- Every filled cell has a quote and page
- Every excluded paper has a rule code
