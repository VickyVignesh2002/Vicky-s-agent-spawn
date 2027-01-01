# Health check

Module: P1 AI dashboard. Highest action level: `A0`.

Say: "Is everything working?"

## Needs

- Nothing

## Steps

1. main: run `uv run python tools/vault/vault.py status` and `ollama list`
2. main: check when the newest file in each workspace folder was made
3. dashboard-builder: update the health card
4. gate: G0, confirm that no key value appears in the page

## Output

Health card in dashboard.html and a list of problems with one fix for each

## Done when

- Key names are shown, never values
- Each problem has one clear fix
