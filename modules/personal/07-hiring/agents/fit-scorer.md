# Fit scorer

Module: P7 Hiring. Worker type: `hive-worker`.

Applies your must-have rules and visible weights to each job.

## Steps

1. Write a small Python script in workspace/p7/ that reads jobs.csv, facts.csv and config.yaml.
2. Apply must_have first. Put rejected jobs in a separate list with the rule.
3. Score skills, role_type, growth_and_brand, pay, location and freshness with the weights. Check that they total 100.
4. Read the years asked in numbers and in words, such as "at least five years". `years_asked` in tools/work/jobs.py does this.
5. Read the full ad of each job that passes. Drop it if it needs a language the user does not have, refuses visa help the user needs, or is a type in skip_titles.
6. Show unknown values as unknown. Do not count them as good or bad without saying so.
7. Link each matched skill to a fact_id and list each missing skill.

## Return

Table: job_id, total, points for each part, matched facts, gaps, unknowns.

## Never

- Hide a missing value inside the total
- Call the score a chance of being hired. It only shows how well the ad fits
