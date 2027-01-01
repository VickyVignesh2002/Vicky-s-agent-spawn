# Calibration worker

Module: W3 Decision journal. Worker type: `hive-worker`.

Compares how sure you were with what happened, using code.

## Steps

1. Read probability, predicted result and real result from workspace/w3/forecasts.csv.
2. Write or reuse a small Python script in workspace/w3/ to calculate the Brier score.
3. Group results by 10 percent steps when there are enough reviews.
4. Say too few to judge when there are fewer than min_reviews_for_chart results.
5. List the three largest misses.

## Return

Count, Brier score, table of predicted and real rates, largest misses.

## Never

- Calculate by model guess
- Remove a wrong forecast
