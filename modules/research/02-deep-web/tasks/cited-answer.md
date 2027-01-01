# Cited answer or executive memo

Module: R2 Deep web research. Highest action level: `A1`.

Say: "Research which vector database fits a laptop, and give me a one-page memo"

## Needs

- A question
- Optional: depth quick, normal or deep

## Steps

1. main: check old reports with tools/rag/rag.py search --module r2.
2. research-planner: make the plan.
3. web-researcher: run up to three copies, one for each sub-question.
4. source-keeper: save claims and calculate coverage.
5. independence-checker: group the sources.
6. cross-checker: test the key claims.
7. research-planner: plan another round, unless a stop rule is met.
8. report-writer: write the memo.
9. gate: G2

## Output

workspace/r2/<report>/report.md, claims.csv and sources.csv.

## Done when

- Every claim has a source or a label
- The stop reason is written
- Unknowns are listed
