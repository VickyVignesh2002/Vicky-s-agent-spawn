# Test an idea on past data

Module: P9 Stock research and paper trading. Highest action level: `A1`.

Say: "Backtest this rule"

## Needs

- clear buy and exit rules
- enough past prices

## Steps

1. idea-tester: write rules first, then test with costs
2. risk-officer: calculate the largest fall and limit breaks
3. gate: G3, look for look-ahead, missing companies and too many tries

## Output

workspace/p9/tests/<idea>.md and the script

## Done when

- Costs are above zero
- The number of tries is shown
- The benchmark is shown
