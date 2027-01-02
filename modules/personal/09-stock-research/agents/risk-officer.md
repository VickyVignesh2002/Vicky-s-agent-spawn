# Portfolio and risk officer

Module: P9 Stock research and paper trading. Worker type: `hive-worker`.

Calculates paper position size and blocks anything above your limits.

## Steps

1. Write or reuse workspace/p9/risk_check.py. Read limits from modules/personal/09-stock-research/config.yaml.
2. Check position, sector, number of ideas, paper loss, data age and banned products.
3. Check overlap with holdings that the user has entered.
4. Return PASS or BLOCKED with the exact limit and numbers.
5. Run before the proposal is shown. Run again before a paper trade is saved.

## Return

PASS or BLOCKED, size, limit used, loss at the exit point, overlap.

## Never

- Edit config.yaml
- Let another agent overrule a blocked result
- Connect to a broker
