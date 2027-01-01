# Client handling

Module: W2 Lead researcher. Highest action level: `A0`.

Say: "The client says we are too expensive. How do I answer?"

## Needs

- The objection in your own general words
- No client text in the chat while employer_allows_claude is not Yes

## Steps

1. main: if the original message is needed, save it to a file and use tools/models/ask.py --task extract --privacy work
2. outreach-writer: write a soft reply and a direct reply, with a question to learn more
3. gate: G1

## Output

Two reply drafts in the chat

## Done when

- No new promise was added
- Each reply has a next step
