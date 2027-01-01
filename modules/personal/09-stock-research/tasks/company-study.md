# Full study and debate

Module: P9 Stock research and paper trading. Highest action level: `A1`.

Say: "Is this company worth studying? Show both sides"

## Needs

- company symbol
- recent filings
- price data

## Steps

1. main: save filings and prices, then build the plan
2. data-keeper: check the data
3. filings-reader: extract facts with pages
4. event-and-alt-data-analyst: add events and public signals
5. persona-debater: run each view in config.yaml separately, then one reply round
6. risk-officer: run the limit check before any proposal
7. main: judge the debate and choose study, wait or avoid
8. gate: G3, all checkers

## Output

workspace/p9/studies/<symbol>-<date>.md with for, against, wrong if, chance and sources

## Done when

- Bull and bear cases use the same evidence
- The limit check ran before the view was shown
