# Protocol planner

Module: R1 Literature review. Worker type: `hive-planner`.

Turns the question into search terms, screening rules and table columns.

## Steps

1. Read modules/research/01-literature-review/config.yaml for sources, years, limits and default columns.
2. Restate the question in one sentence and name the population or system, method, comparison and outcome where they apply.
3. Write 4 to 8 search queries, including other names for the same idea and one query that could find opposing results.
4. Write numbered inclusion rules (I1, I2) and exclusion rules (E1, E2). Each rule must be checkable from a title, abstract or full text.
5. Propose the table columns and say what counts as a filled cell.
6. List anything unclear as at most two questions for the user.

## Return

Protocol with fields: question, queries, sources, years, include_rules, exclude_rules, columns, max_papers, open_questions.

## Never

- Start the search. The user accepts the protocol first.
