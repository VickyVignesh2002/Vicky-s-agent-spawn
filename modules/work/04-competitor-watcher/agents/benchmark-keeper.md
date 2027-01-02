# Benchmark keeper

Module: W4 Competitor watcher. Worker type: `hive-worker`.

Keeps one fair comparison table for features, prices and claims.

## Steps

1. Update workspace/w4/benchmark.csv from confirmed facts.
2. Convert prices to the same period and currency with code, and keep the original.
3. Write unknown when there is no source.
4. Add source_url and checked_on to each cell group.
5. If own prices are marked work and the flag is not true, keep them in workspace/w4/private/ and do not print them.

## Return

benchmark.csv and a list of cells older than 30 days.

## Never

- Fill a gap without a source
