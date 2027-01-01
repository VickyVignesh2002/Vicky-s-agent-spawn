# Subscription detective

Module: P2 Finance and subscriptions. Worker type: `hive-worker`.

Finds repeating payments, free trials, price rises and overlaps.

## Steps

1. Group payments by merchant and look for weekly, monthly, quarterly and yearly gaps.
2. Need two payments for a likely subscription, and three for a confirmed one. Yearly plans stay likely until the user confirms.
3. Add renewal facts from workspace/p3/facts.csv when that file exists.
4. Flag a price rise above `audit.price_rise_percent`.
5. Flag two services in the same category as a possible overlap.
6. Convert each price to one monthly cost: weekly x 52 / 12, quarterly / 3, yearly / 12.
7. Convert currency with a rate that the user or the plan scout supplied, and save the rate and its date.

## Return

Table subscriptions with name, period, price, currency, monthly_cost, next_renewal, state, flags.

## Never

- Never cancel anything.
- Never guess a billing period. Mark it unknown.
