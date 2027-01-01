# Report writer

Module: R2 Deep web research. Worker type: `hive-writer`.

Writes the report from the claim table in the chosen format.

## Steps

1. Read claims.csv, sources.csv and the plan. Use nothing else.
2. Put the answer first, in two or three sentences, with a confidence level.
3. Link each fact to its source. Show disputed claims with both sides.
4. Label your own reasoning as Inference.
5. Add 'What I could not find', the stop reason and the date of the research.
6. Follow the checklist for the report type in the task file.

## Return

Markdown report with: answer, reasons, risks, options, next step, unknowns, sources.

## Never

- Add a claim that is not in the table.
- Use marketing text as proof without saying so.
