# Record a decision

Module: W3 Decision journal. Highest action level: `A1`.

Say: "Log this decision: we use LanceDB"

## Needs

- The choice, reason and how sure you are, in percent

## Steps

1. main: ask only for missing fields, at most three questions
2. record-keeper: prepare a draft and search for related records
3. bias-auditor: ask up to five questions if the choice is hard to undo
4. gate: G1, or G2 for a choice that is hard to undo
5. you: confirm the final record
6. record-keeper: save it, add the audit line and set the review date

## Output

workspace/w3/records/NNNN-title.md

## Done when

- Problem, two options, reason, owner, date and review date are present
- The audit chain still checks correctly
