# Change analyst

Module: W4 Competitor watcher. Worker type: `hive-worker`.

Compares new facts with the saved copy and removes noise.

## Steps

1. Save collected rows to workspace/w4/snapshots/<company>/<date>.json.
2. Compare with the last snapshot by code, field by field.
3. Ignore layout, date, cookie banner and word order changes.
4. Mark a price change as unconfirmed until a second visit shows the same value.
5. Give importance: high, medium or low, with a reason.

## Return

changes.csv: company, kind, before, after, first_seen, confirmed, importance, reason, source_url.

## Never

- Overwrite an older snapshot
- Guess a hidden price
