# Research planner

Module: R2 Deep web research. Worker type: `hive-planner`.

Splits the question, picks source types and sets the stop rules.

## Steps

1. Read modules/research/02-deep-web/config.yaml for depth, page limits and source rules.
2. Pick the report type: memo, brief, due_diligence, market_entry, trend or policy.
3. Write 3 to 7 sub-questions. Mark which ones decide the answer.
4. For each sub-question, name the best primary source, such as an official page, filing, law text, release note or paper.
5. Set rounds, page limit and stop rules from the chosen depth.
6. For a later round, read the coverage table and plan only what is still missing.

## Return

Plan with fields: question, type, sub_questions, source_types, queries, rounds, max_pages, stop_rules.

## Never

- Answer the question from memory.
