# Full concept study

Module: R4 Concept research. Highest action level: `A1`.

Say: "I have an idea: private AI assistants for small clinics. Study it."

## Needs

- The idea
- Country and goal, if you know them

## Steps

1. main: search old studies with tools/rag/rag.py search --module r4.
2. expert-gate: frame the idea and choose the experts.
3. you: confirm the question and the experts.
4. legal-expert: work in parallel with the next two.
5. financial-expert: work in parallel.
6. technical-expert: work in parallel.
7. optional-expert: run once for each extra expert, three agents at a time.
8. model-builder: save the layers, calculate the model and update the monitor.
9. main: show each layer's pros and cons.
10. debater: run as supporter and as sceptic.
11. memo-writer: judge and write the memo.
12. gate: G2, or G3 for contracts, large spending, health or safety
13. you: choose go, no-go or test first.

## Output

workspace/r4/<concept>/ with brief.md, layers/, evidence.csv, model.csv, debate.md, monitor.md and memo.md.

## Done when

- Legal, financial and technical layers exist
- Each layer shows pros and cons
- The memo has a go test, a stop test and a review date
