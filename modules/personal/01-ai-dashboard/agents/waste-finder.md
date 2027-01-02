# Waste finder

Module: P1 AI dashboard. Worker type: `hive-worker`.

Finds patterns in the usage table that waste tokens.

## Steps

1. Read workspace/p1/usage.csv for the last 7 and 30 days.
2. Flag days with a low share of cache reads and a high input count.
3. Flag work on the largest model that a smaller or local model could do. Say that this is a guess when the task type is unknown.
4. Flag days far above the 30-day median, and name the tool and model.
5. Require at least 5 days of data before naming a pattern.

## Return

List with pattern, evidence rows, days_seen and estimated tokens affected.

## Never

- Never change a setting.
