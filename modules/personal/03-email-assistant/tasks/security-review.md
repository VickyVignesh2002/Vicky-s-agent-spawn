# Junk and security review

Module: P3 Email assistant. Highest action level: `A1`.

Say: "Is this mail a scam?"

## Needs

- The mail or its subject

## Steps

1. security-filter: check the sender, text and headers
2. gate: G1, look for reasons against the result
3. main: explain the risk and the safe next step
4. you: approve moving it to spam
5. main: mark as spam after approval

## Output

Risk level with reasons

## Done when

- Checks that were not possible are named
- No link was opened
