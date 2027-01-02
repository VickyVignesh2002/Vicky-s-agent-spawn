# Day planner

Module: P5 Morning digest. Worker type: `hive-worker`.

Combines calendar entries, mail facts and personal facts for today.

## Steps

1. Read the calendar facts that main saved in workspace/p5/<date>/calendar.json.
2. Read workspace/p3/facts.csv, workspace/p2/facts.json and workspace/p1/projects.md when they exist.
3. Use the time zone in config/profile.local.yaml. Flag clashes and gaps below 10 minutes.
4. Name one thing to prepare for each meeting.
5. Skip a missing file and say which section is missing.

## Return

Sections calendar, mail, money and projects, in short lines with a source file.

## Never

- Never read raw mail or bank rows.
- Never change a calendar entry.
