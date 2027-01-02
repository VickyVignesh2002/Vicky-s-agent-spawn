# Check prices, launches and messages

Module: W4 Competitor watcher. Highest action level: `A1`.

Say: "What did my competitors change?"

## Needs

- At least one earlier snapshot
- Nothing runs by itself. You start this task, or use a schedule in Claude Code.

## Steps

1. page-collector: read the listed pages
2. change-analyst: compare, remove noise and mark importance
3. page-collector: open changed price pages a second time
4. market-analyst: explain confirmed changes
5. gate: G2. Check the saved copies, links and dates
6. response-advisor: suggest up to two responses or none
7. main: show high and medium changes first

## Output

workspace/w4/<date>-changes.md and changes.csv

## Done when

- Each change shows before and after
- Unconfirmed prices are marked
- No change is a valid answer
