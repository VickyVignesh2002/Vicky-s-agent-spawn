# Import statements

Module: P2 Finance and subscriptions. Highest action level: `A1`.

Say: "Import my January statement"

## Needs

- CSV or PDF statement in workspace/p2/statements/

## Steps

1. importer: clean the file and check the balance
2. you: fix or confirm unclear rows
3. categorizer: label the payments
4. gate: G0, check balances, duplicates and currency
5. main: show totals and unsure labels, without printing bank rows

## Output

workspace/p2/money.sqlite and workspace/p2/import-report.md

## Done when

- Opening balance plus rows equals closing balance
- A second import of the same file adds no rows
