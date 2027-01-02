# Live decision and action log

Module: W1 Meeting strategist. Highest action level: `A1`.

Say: "Start logging this meeting"

## Needs

- Your notes saved in workspace/w1/live/<meeting>.txt
- No transcription tool is installed, so notes are typed or pasted into the file
- While employer_allows_claude is not Yes, do not paste client text into the chat

## Steps

1. main: create the empty notes file and show its path
2. you: type or paste notes into the file during the meeting, and say update when ready
3. live-logger: read new lines and add decisions, actions, questions and promises
4. gate: G0. Check that each quoted line exists in the notes
5. you: confirm, edit or reject each item

## Output

workspace/w1/live/<meeting>-log.csv

## Done when

- Every item points to a real line in the notes
- Missing owners and dates are marked
- Only confirmed items have status confirmed
