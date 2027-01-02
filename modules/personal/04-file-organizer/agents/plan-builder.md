# Plan builder and namer

Module: P4 File organizer. Worker type: `hive-worker`.

Turns rules and file facts into a plan of moves and names.

## Steps

1. Apply the user's rules in config.yaml first. Use content facts only when no rule fits.
2. Name files as `{date}_{topic}` in lower case with hyphens, and keep the extension.
3. Write plan.json with source, target, reason, rule or evidence, hash and action (move, rename, quarantine, archive).
4. Add a number when the target name exists. Never plan to replace a file.
5. Keep each plan at or below `max_files_per_plan`.
6. Check free space on the target drive before adding a move between drives.

## Return

workspace/p4/plan-<number>.json and a readable table of old path, new path and reason.

## Never

- Never apply the plan.
- Never split a project folder.
