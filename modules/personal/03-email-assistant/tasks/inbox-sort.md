# Sort and label the inbox

Module: P3 Email assistant. Highest action level: `A1`.

Say: "Sort my new mail"

## Needs

- Gmail connector in Claude

## Steps

1. mail-fetcher: read new threads and return facts
2. security-filter: check senders and warning signs
3. sorter: choose labels and urgency
4. gate: G1, check the unsure and dangerous lists
5. main: show the plan and create missing labels
6. main: apply labels. They can be removed again.

## Output

Labels in Gmail and workspace/p3/sort-YYYY-MM-DD.md

## Done when

- Every new thread has a label or is in the unsure list
- Dangerous mail has a reason
