# Bulk clean-up and unsubscribe

Module: P3 Email assistant. Highest action level: `A2`.

Say: "Clean my newsletters"

## Needs

- Gmail connector in Claude

## Steps

1. newsletter-cleaner: group senders and give advice
2. security-filter: check unknown senders
3. main: show one preview with counts, senders and examples
4. you: choose which senders to archive, trash or leave
5. main: apply label, archive or trash in batches up to the limit
6. main: give the unsubscribe steps for the chosen senders. You press the button.
7. gate: G0, compare the changed count with the preview

## Output

workspace/p3/cleanup-YYYY-MM-DD.md with thread IDs for undo

## Done when

- Changed count equals the approved count
- Mail is in Trash and not deleted for ever
