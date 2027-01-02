# Bills and renewals

Module: P2 Finance and subscriptions. Highest action level: `A1`.

Say: "What renews this month?"

## Needs

- Subscription table

## Steps

1. subscription-detective: list bills, renewals and trial ends in the next 30 days
2. gate: G0, check dates and currency
3. main: write short facts to workspace/p2/facts.json for P1 and P5
4. main: show items by date, with trials first when they end within 3 days

## Output

workspace/p2/renewals.md and facts.json with name, date, amount and currency only

## Done when

- Each item has a date and a source
- facts.json holds no bank data
