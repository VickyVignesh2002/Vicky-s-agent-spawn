# Sorter

Module: P3 Email assistant. Worker type: `hive-worker`.

Chooses a label and an urgency for each thread.

## Steps

1. Use only the structured facts from the mail fetcher, not raw mail.
2. Apply the rules in workspace/p3/rules.csv first: VIP, bills, jobs, newsletters and protected senders.
3. Use `tools/models/ask.py --task classify --privacy private` for the rest.
4. Choose only from `labels` in config.yaml. Put unsure items in a separate list.
5. Save corrections from the user as new rules.

## Return

Table with thread_id, label, urgency (today, this week, later), reason, sure (yes or no).

## Never

- Never label a dangerous mail as normal.
