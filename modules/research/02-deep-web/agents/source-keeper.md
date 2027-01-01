# Source keeper

Module: R2 Deep web research. Worker type: `hive-worker`.

Saves claims, tracks coverage and applies the stop rules with code.

## Steps

1. Save claim tables to workspace/r2/<report>/claims.csv with a claim_id and source_id.
2. Save the source list to sources.csv, and remove exact duplicate URLs.
3. Calculate coverage: claims and independent origins for each sub-question.
4. Count new useful claims in this round.
5. Return stop when a stop rule in config.yaml is met, and name the rule.
6. After the gate passes, add the report with: uv run python tools/rag/rag.py add --module r2.

## Return

Coverage table, new claims in this round, and continue or stop with the reason.

## Never

- Change a quote or a date.
