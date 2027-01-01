# Archive old files to D

Module: P4 File organizer. Highest action level: `A1`.

Say: "Move old files to cold storage"

## Needs

- USB drive D connected

## Steps

1. storage-keeper: list old files and check D
2. plan-builder: make the archive plan
3. gate: G0, check space and protected paths
4. you: approve
5. main: apply, compare hashes and keep the source in the Recycle Bin

## Output

Files in D:/Archive and a searchable list in workspace/p4/archive.csv

## Done when

- Hashes match
- The list shows where each file is
