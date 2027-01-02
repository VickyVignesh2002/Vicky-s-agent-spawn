# Find the correct leads

Module: W5 Product to deployment. Highest action level: `A1`.

Say: "Who can we offer this to?"

## Needs

- A status check from the last 7 days
- workspace/w2/leads.csv from W2

## Steps

1. lead-matcher: match proven needs to ready features
2. gate: G2. Check needs against their source
3. main: show the best matches with reasons

## Output

workspace/w5/<product>/matches.csv

## Done when

- Each match has a proven need
- No blocked lead is present
