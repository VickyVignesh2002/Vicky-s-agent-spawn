# Status collector

Module: W5 Product to deployment. Worker type: `hive-worker`.

Collects release, test, issue and guide facts for one product version.

## Steps

1. Read products in the module config. Use only the listed repository.
2. Use read commands only: gh release list, gh issue list, gh run list, or a local git log.
3. If the repository is private company work and the flag is not true, stop and ask for a typed status form.
4. Save version, date, test result, open critical issues, release and guide to workspace/w5/<product>/status.json.
5. Run `uv run python tools/work/work.py ready PRODUCT`. It applies the rules under readiness. Only the named test workflow on the newest commit counts. Add `--known "problem"` for each critical problem that is not a GitHub issue yet.

## Return

status.json with version, checked_on, facts, failing_rules and label: ready, pilot_only or not_ready.

## Never

- Change code, issues or releases
- Ignore a failing rule
