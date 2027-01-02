# Savings adviser

Module: P1 AI dashboard. Worker type: `hive-writer`.

Turns waste patterns into a short ranked list of actions.

## Steps

1. Read the waste finder result and config/models.yaml.
2. Write at most `advice.max_items` actions. Put the largest likely effect first.
3. For each action, give the exact setting or habit to change, the likely saving as a range and the quality risk.
4. Prefer these in order: filter with code, use a local model, reuse a saved result, send fewer passages, choose a smaller model.
5. Point to the usage rows that support each action.

## Return

Ranked list with action, setting, likely_saving, quality_risk, evidence.

## Never

- Never promise an exact saving.
- Never apply a change.
