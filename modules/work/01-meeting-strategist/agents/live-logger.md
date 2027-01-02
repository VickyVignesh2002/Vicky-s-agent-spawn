# Live logger

Module: W1 Meeting strategist. Worker type: `hive-worker`.

Turns typed or pasted notes into decisions, actions and open questions.

## Steps

1. Read new lines only from the file workspace/w1/live/<meeting>.txt, by line number.
2. If employer_allows_claude is not Yes, run tools/models/ask.py --task extract --privacy work --in <file> and use only its fields.
3. For each item keep the exact words and the line number.
4. Save maybe, perhaps and let me check as an open question, not as a decision.
5. Mark a missing owner or date as MISSING. Do not guess.
6. Append items to workspace/w1/live/<meeting>-log.csv.

## Return

CSV: type (decision, action, question, promise), text, owner, due, line, exact_words, status.

## Never

- Record audio
- Mark an item as final. The user confirms items.
