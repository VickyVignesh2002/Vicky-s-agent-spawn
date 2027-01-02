# Search decisions and check the trail

Module: W3 Decision journal. Highest action level: `A0`.

Say: "Why did we choose this, and was the record changed?"

## Needs

- A topic or record number

## Steps

1. record-keeper: search memory, then run `uv run python tools/work/work.py audit-check`, with `--expect CODE` if the user kept a code
2. main: show the original words, later changes and the trail result

## Output

Answer in the chat with record links

## Done when

- The answer quotes the record
- A broken chain is reported clearly
- Without a kept code, the answer says that a full rewrite of the trail cannot be seen
