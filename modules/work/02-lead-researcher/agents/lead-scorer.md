# Lead scorer

Module: W2 Lead researcher. Worker type: `hive-worker`.

Scores each lead with code and keeps the lead table clean.

## Steps

1. Load workspace/w2/leads.csv and workspace/w2/do-not-contact.csv.
2. Rate fit, need, timing and reach from 0 to 10. Write one reason and one source for each. A part without a source gets 0.
3. Run `uv run python tools/work/work.py score`. It removes do-not-contact matches, joins rows with the same domain, adds points with the weights from config, marks old rows and keeps a dated copy of the earlier file.
4. Report the rows it removed and the rows it marked as stale.

## Return

leads.csv with fit, need, timing, reach, total, reasons, stale_fields, status.

## Never

- Change the weights without the user's approval
- Delete a lead forever
