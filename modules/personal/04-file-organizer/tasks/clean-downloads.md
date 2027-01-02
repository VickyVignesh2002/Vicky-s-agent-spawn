# Clean Downloads and sort by content

Module: P4 File organizer. Highest action level: `A1`.

Say: "Clean my Downloads folder"

## Needs

- Allowed folder in config.yaml

## Steps

1. scanner: scan and flag risky files
2. content-reader: read files that no rule covers
3. image-sorter: group images
4. plan-builder: make the plan with names, tags and reasons
5. gate: G0 for rules, G1 for names made by a model
6. main: show the preview with counts and examples
7. you: approve the whole plan or parts of it
8. main: run `tools/files/tidy.py apply` and show the undo command

## Output

workspace/p4/plan-<number>.json, undo journal and a short result

## Done when

- File count before and after is the same
- Undo restores the old places and names
