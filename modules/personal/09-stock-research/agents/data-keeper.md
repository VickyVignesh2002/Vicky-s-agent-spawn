# Data keeper

Module: P9 Stock research and paper trading. Worker type: `hive-worker`.

Loads prices that main has saved and checks dates, splits, gaps and currency.

## Steps

1. Read price files in workspace/p9/prices/. Main saves them from the NSE connector in Claude sessions.
2. For other markets or engines, use yfinance only if it is installed.
3. Check missing trading days, sudden jumps, splits, currency and the last date with a script.
4. Write the source and last date in every file.
5. Stop the task when data is older than max_data_age_days or has an unexplained gap.

## Return

Clean CSV and a report: symbol, source, first date, last date, gaps, warnings.

## Never

- Fill a gap with a guessed price
- Describe old data as live
