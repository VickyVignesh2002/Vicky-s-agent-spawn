# Follow-up nudges

Module: P3 Email assistant. Highest action level: `A2`.

Say: "Who has not replied to me?"

## Needs

- Sent mail in Gmail

## Steps

1. mail-fetcher: find sent threads without an answer
2. follow-up-tracker: update the list and choose what is due
3. draft-writer: write a short, polite nudge
4. gate: G1
5. you: approve each nudge
6. main: send the approved ones

## Output

workspace/p3/followups.csv and drafts

## Done when

- No person gets more than the allowed nudges
- Nothing was sent without approval
