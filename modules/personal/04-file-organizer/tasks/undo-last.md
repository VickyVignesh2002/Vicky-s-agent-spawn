# Undo a file plan

Module: P4 File organizer. Highest action level: `A1`.

Say: "Undo the last clean-up"

## Needs

- The journal of that plan

## Steps

1. main: show which files will return
2. main: run `uv run python tools/files/tidy.py undo`
3. gate: G0, compare hashes and places

## Output

Result with restored and skipped files

## Done when

- Every file is restored or listed with a reason
