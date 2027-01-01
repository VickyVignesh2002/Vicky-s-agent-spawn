# Check watch health

Module: R3 Radar. Highest action level: `A1`.

Say: "Which watches are broken?"

## Needs

- Some finished runs

## Steps

1. snapshot-keeper: read runs.csv and list failed, blocked and silent watches.
2. watch-planner: suggest a repair or removal.
3. you: approve the changes.

## Output

workspace/r3/<date>-health.md.

## Done when

- Each broken watch has a cause or 'unknown'
