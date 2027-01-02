# Which market could I study?

Module: P9 Stock research and paper trading. Highest action level: `A1`.

Say: "Which market can I invest in from where I live?"

## Needs

- residence, NRI status, account type
- goal, time frame and loss limit

## Steps

1. main: read your status from config/profile.local.yaml and ask what is missing
2. market-analyst: compare markets with sources
3. gate: G3, check each rule, country and date
4. main: show the comparison and the questions for your bank or adviser

## Output

workspace/p9/market/choice-<date>.md

## Done when

- Unknown access is marked unknown
- Each rule has a source and date
