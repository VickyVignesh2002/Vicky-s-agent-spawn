# Refresh an old report

Module: R2 Deep web research. Highest action level: `A1`.

Say: "Update last month's vector database memo"

## Needs

- An old report in workspace/r2/

## Steps

1. main: load the old claims.csv and sources.csv.
2. web-researcher: open the old sources again and look for newer ones.
3. cross-checker: mark each claim as same, changed or gone.
4. report-writer: put the changes first.
5. gate: G2

## Output

workspace/r2/<report>/update-<date>.md.

## Done when

- Changed claims show the old and new value
- Dead links are listed
