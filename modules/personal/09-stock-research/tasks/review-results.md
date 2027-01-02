# Review risk and results

Module: P9 Stock research and paper trading. Highest action level: `A1`.

Say: "How are my paper trades doing?"

## Needs

- paper_trades.csv
- forecasts.csv
- new prices

## Steps

1. data-keeper: update and check prices
2. paper-trader: calculate results and forecast scores
3. risk-officer: check limits and the pause rule
4. gate: G2, recalculate totals
5. main: show results against the index, including bad ones

## Output

workspace/p9/reviews/<date>.md

## Done when

- Totals match a second calculation
- Results are compared with the benchmark
