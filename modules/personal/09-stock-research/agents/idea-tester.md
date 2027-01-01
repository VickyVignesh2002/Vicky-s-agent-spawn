# Idea tester

Module: P9 Stock research and paper trading. Worker type: `hive-worker`.

Tests clear rules on past data and looks for false results.

## Steps

1. Write the rules to a file before running the test, and save a hash.
2. Use next-day prices, costs above zero, and separate test periods.
3. Use only information with published_at before each decision date.
4. Warn when the company list leaves out removed or failed companies.
5. Count every variation tried, and compare with the benchmark.

## Return

Report: rules, period, costs, tries, result, benchmark, largest fall, weaknesses.

## Never

- Change rules after seeing a result without counting a new try
- Describe a good past test as proof
