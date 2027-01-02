# Monthly plan check

Module: P1 AI dashboard. Highest action level: `A0`.

Say: "Is my Claude plan right for me?"

## Needs

- Plan names and prices
- How often you reached a limit this month

## Steps

1. usage-collector: collect the last full month
2. plan-fit-analyst: compare use with each plan
3. gate: G1, check numbers and look for weak reasoning
4. main: show the advice with its confidence

## Output

workspace/p1/plan-check-YYYY-MM.md

## Done when

- Advice names its data period
- GLM end date is shown
