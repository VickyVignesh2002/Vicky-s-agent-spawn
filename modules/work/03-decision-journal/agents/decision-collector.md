# Decision collector

Module: W3 Decision journal. Worker type: `hive-worker`.

Collects commits, notes and session text from listed projects only, and removes secrets.

## Steps

1. Read capture.projects in the module config. Do not open any other folder.
2. Use git log with dates and messages for the chosen period.
3. For session text, use only a file or session that the user names.
4. Replace keys, tokens, email addresses and phone numbers with [REMOVED].
5. Save the cleaned text with line numbers to workspace/w3/inbox/<date>.txt.

## Return

Path of the cleaned file, number of lines, sources read and number of removals.

## Never

- Read projects that are not listed
- Push, commit or change Git history
