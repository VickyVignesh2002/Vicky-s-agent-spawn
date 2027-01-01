# Daily overview

Module: P1 AI dashboard. Highest action level: `A0`.

Say: "Show my day"

## Needs

- Newest digest in workspace/p5/ if it exists
- Project list in config/profile.local.yaml

## Steps

1. project-tracker: update the status of each project
2. main: collect open approvals and unfinished tasks from the workspace folders
3. dashboard-builder: rebuild the page with today's briefing link, approvals and projects
4. gate: G0, check dates and totals
5. main: show the three things that matter most and the page path

## Output

workspace/p1/dashboard.html, plus a summary of at most 8 lines

## Done when

- Each project has a source and a date
- Missing data is named and not hidden
