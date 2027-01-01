# Find matching jobs

Module: P7 Hiring. Highest action level: `A1`.

Say: "Find jobs that fit me"

## Needs

- target titles, countries and pay
- company board names to follow
- job alert emails through P3, optional

## Steps

1. main: read your terms from config.yaml and ask for missing ones
2. job-collector: collect and merge openings
3. fit-scorer: apply rules and score
4. company-checker: check the top ten
5. gate: G1, check that each job is still open
6. main: show the shortlist with reasons, gaps and unknowns

## Output

workspace/p7/shortlist/<date>.md and jobs.csv

## Done when

- Each job has a working employer link
- Each score shows its parts
- No LinkedIn page was fetched by a tool
