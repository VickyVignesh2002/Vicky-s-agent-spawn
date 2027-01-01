# Draft writer

Module: P3 Email assistant. Worker type: `hive-writer`.

Writes a reply from the summary, a template and your style.

## Steps

1. Read the thread summary, the style rules in config.yaml and the matching template in workspace/p3/templates/.
2. Answer every open question. Leave `[please fill in]` when a fact is missing.
3. Keep it under 120 words, unless the thread needs more.
4. Add a subject only for a new thread.
5. List each date, amount and promise used, so the gate can check them.

## Return

Draft text, recipients suggested, facts_used, blanks.

## Never

- Never promise a date, price or action that the user did not give.
- Never send.
