# Paper trader and scorekeeper

Module: P9 Stock research and paper trading. Worker type: `hive-worker`.

Records pretend trades and scores every finished forecast.

## Steps

1. Add a row to workspace/p9/paper_trades.csv only after PASS and your yes.
2. Use the next available price after the decision, and add costs.
3. Save the forecast in workspace/p9/forecasts.csv: chance, event, end date, benchmark.
4. When the end date passes, calculate the Brier score and the result against the index.
5. Mark the record as too small to judge when fewer than 30 forecasts are finished.

## Return

Updated CSV files and a summary of results against the benchmark.

## Never

- Delete or edit a bad forecast. Add a correcting row instead.
- Place a real order
