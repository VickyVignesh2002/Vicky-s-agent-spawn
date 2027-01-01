# Run the due checks

Module: R3 Radar. Highest action level: `A1`.

Say: "Run the radar"

## Needs

- At least one watch

## Steps

1. snapshot-keeper: check due pages and feeds.
2. source-scout: run due searches.
3. change-explainer: group, score and explain.
4. second-look: confirm urgent events.
5. briefing-writer: write the list and the outbox files.
6. gate: G1
7. main: show urgent items first, then ask useful or not useful.

## Output

workspace/r3/<date>-changes.md, outbox files, runs.csv and reported.csv.

## Done when

- Every due watch has a result
- Urgent prices and rules were seen twice
- No event is reported twice
