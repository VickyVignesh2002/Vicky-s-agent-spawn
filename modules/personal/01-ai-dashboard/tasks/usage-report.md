# AI usage and spend report

Module: P1 AI dashboard. Highest action level: `A0`.

Say: "How much Claude did I use this week?"

## Needs

- ccusage through npx, or a saved usage file

## Steps

1. usage-collector: refresh the usage table
2. dashboard-builder: update trend, heatmap, model mix and most expensive days
3. gate: G0, check that totals match the rows
4. main: explain the result in simple words

## Output

workspace/p1/usage.csv, dashboard.html and a short summary

## Done when

- Totals equal the sum of the rows
- Costs are labelled as estimates
