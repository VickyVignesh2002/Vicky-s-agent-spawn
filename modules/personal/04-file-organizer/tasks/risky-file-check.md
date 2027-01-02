# Check for malicious files

Module: P4 File organizer. Highest action level: `A1`.

Say: "Is this file safe?"

## Needs

- File path, or the Downloads folder

## Steps

1. scanner: check type, extension, source and Defender result
2. gate: G0, confirm that the scan finished
3. main: explain the result and what was not checked
4. you: approve quarantine
5. main: move it to quarantine through a tidy plan

## Output

Result with checks done, checks not possible and next step

## Done when

- The file was never opened
- The limits of the check are named
