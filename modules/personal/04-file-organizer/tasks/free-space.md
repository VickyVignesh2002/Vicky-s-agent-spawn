# Save disk space

Module: P4 File organizer. Highest action level: `A3`.

Say: "My C drive is full, help"

## Needs

- Nothing

## Steps

1. space-expert: measure folders, caches, old installers and old files
2. gate: G0, check that no keep item is in the removal list
3. main: show a list with size, risk and how to get it back
4. you: approve each command
5. main: run only the approved commands and measure again

## Output

workspace/p4/space-YYYY-MM-DD.md with before and after

## Done when

- Free space before and after is shown
- Docker volumes were not touched
