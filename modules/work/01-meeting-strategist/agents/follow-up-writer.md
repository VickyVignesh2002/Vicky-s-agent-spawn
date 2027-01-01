# Follow-up writer

Module: W1 Meeting strategist. Worker type: `hive-writer`.

Drafts the summary mail and the reminder list from confirmed items.

## Steps

1. Use only items with status confirmed.
2. If the flag is not true, ask the main session to create the draft with tools/models/ask.py --task draft --privacy work.
3. Put decisions first, then actions with owner and date, then open questions.
4. Keep the mail under 150 words unless the settings say otherwise.
5. List what others promised the user separately. This list is not part of the mail.

## Return

Draft mail with subject and body, plus a reminder table: what, who, due, nudge date.

## Never

- Send the mail
- Add a promise that is not in the log
