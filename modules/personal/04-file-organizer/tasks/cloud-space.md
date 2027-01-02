# Check cloud storage

Module: P4 File organizer. Highest action level: `A0`.

Say: "How full are my OneDrive and Google Drive?"

## Needs

- rclone installed and signed in by you

## Steps

1. storage-keeper: read space and large files with rclone, read only
2. gate: G0, check dates and totals
3. main: show space and suggestions. You delete cloud files yourself.

## Output

workspace/p4/cloud.md

## Done when

- Each service shows used and free space with a date
