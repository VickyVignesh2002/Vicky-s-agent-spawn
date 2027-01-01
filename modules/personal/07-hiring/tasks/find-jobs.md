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
6. main: where pay is not published, add an expected range with its source. Mark it "expected", never as the employer's offer
7. main: publish the shortlist as a table artifact (a private page). In Codex, or if artifacts are not available, save the same table as an HTML file

## Output

- One table artifact: role, company, company type, product in simple words, location and work mode, pay or expected pay, work, fit, gaps, date, where and how to apply. It can be sorted and filtered, and reads well on a phone
- workspace/p7/shortlist/<date>.md and jobs.csv

The page never names the user or their employer.

## Done when

- Each job has a working employer link
- Each score shows its parts
- Startups, remote jobs that allow the user's country and remote jobs elsewhere were all searched
- Every job has published pay, or an expected range with a source
- No LinkedIn page was fetched by a tool
