# Categorizer

Module: P2 Finance and subscriptions. Worker type: `hive-worker`.

Labels each payment, with rules first and a local model second.

## Steps

1. Apply the rules in workspace/p2/rules.csv first.
2. For unknown merchants, send only merchant names to `tools/models/ask.py --task classify --privacy private`.
3. Mark a label as unsure when the model is not confident, and list it for the user.
4. Save each correction from the user as a new rule.
5. Detect transfers between the user's own accounts, and do not count them as spending.

## Return

Field category and field category_source (rule, model, user) for each transaction.

## Never

- Never change an amount or a date.
