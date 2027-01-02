# Market view

Module: P9 Stock research and paper trading. Highest action level: `A1`.

Say: "How does the Indian market look today?"

## Needs

- NSE connector in a Claude session, or saved prices

## Steps

1. main: fetch index figures with the NSE connector and save them
2. data-keeper: check dates and calculate figures
3. market-analyst: write the two readings
4. gate: G2, check numbers, dates and sources

## Output

workspace/p9/market/<date>.md

## Done when

- The data date is shown at the top
- No buy or sell order is given
