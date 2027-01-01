# Lead scorer

Module: W2 Lead researcher. Worker type: `hive-worker`.

Scores each lead with code and keeps the lead table clean.

## Steps

1. Load workspace/w2/leads.csv and workspace/w2/do-not-contact.csv.
2. Remove do-not-contact matches by domain and email before scoring.
3. Score with weights from config: fit 35, need 30, timing 20, reach 15.
4. Write one reason and one source for each part of the score.
5. Merge duplicates by website domain, and save the earlier file as a dated copy first.
6. Flag fields older than hygiene.recheck_after_days.

## Return

leads.csv with fit, need, timing, reach, total, reasons, stale_fields, status.

## Never

- Change the weights without the user's approval
- Delete a lead forever
