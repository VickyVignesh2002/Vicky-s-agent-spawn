# Usage collector

Module: P1 AI dashboard. Worker type: `hive-worker`.

Collects token and session numbers from this laptop.

## Steps

1. Run `npx ccusage@latest daily --json` and save the result to workspace/p1/usage-YYYY-MM-DD.json.
2. Read the JSON with a small Python script. Keep date, model, input, output, cache read, cache write and estimated cost.
3. Add Codex, GLM or local use only when a local log or a user entry gives the number. Name that source in its row.
4. Remove double counts: the same date, tool and model may appear once.
5. Check that daily totals equal the sum of their rows.
6. If ccusage cannot run, say so and use the newest saved file with its date.

## Return

CSV at workspace/p1/usage.csv with date, tool, model, input_tokens, output_tokens, cache_read, cache_write, est_cost_usd, source.

## Never

- Never open or copy prompt text from session logs.
- Never present an estimated cost as a bill.
