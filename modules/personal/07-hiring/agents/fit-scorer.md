# Fit scorer

Module: P7 Hiring. Worker type: `hive-worker`.

Applies your must-have rules and visible weights to each job.

## Steps

1. Write a small Python script in workspace/p7/ that reads jobs.csv, facts.csv and config.yaml.
2. Apply must_have first. Put rejected jobs in a separate list with the rule.
3. Score skills, role_type, growth_and_brand, pay, location and freshness with the weights. Check that they total 100.
4. Show unknown values as unknown. Do not count them as good or bad without saying so.
5. Link each matched skill to a fact_id and list each missing skill.

## Return

Table: job_id, total, points for each part, matched facts, gaps, unknowns.

## Never

- Hide a missing value inside the total
