# End-of-session sweep

Module: W3 Decision journal. Highest action level: `A1`.

Say: "Sweep this session for decisions"

## Needs

- You start this task yourself. An automatic session-end hook is optional and is not installed.

## Steps

1. main: list decisions made in this session, with the exact words
2. adr-extractor: fill the fields from a cleaned summary file
3. record-keeper: remove decisions that are already recorded
4. gate: G1
5. you: choose which ones to keep
6. record-keeper: save the chosen records

## Output

Short list in the chat, accepted records in workspace/w3/records/

## Done when

- No record was saved without confirmation
- Secrets are not present in the files
