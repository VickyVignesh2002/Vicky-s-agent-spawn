# Find jobs posted today

Module: P7 Hiring. Highest action level: `A1`.

Say: "Show me today's new jobs"

## Needs

- your terms in config.yaml or config/profile.local.yaml
- company boards in workspace/p7/boards.txt, one on each line, such as `ashby openai`
- the last shortlist, so that old jobs are not shown as new

## Steps

1. main: run `uv run python tools/work/jobs.py fresh --since <yesterday>`. Yesterday is included because of time zones. With more than 150 boards, add `--part 1/4` to `--part 4/4` and run the parts at the same time. If nothing is found, run it once with an earlier date to see that the tool still works
2. job-collector: read today's leads on the job sites in tools/tools.md, then find each job and its date on the employer's own page
3. main: remove jobs that are already in the last shortlist
4. fit-scorer: score each new job by code, then read the full ad. Keep show_minimum_score or more
5. company-checker: check each company that is new to the list
6. gate: G1, open each link in a real browser. Check the date, pay, years, language and visa words again
7. main: add the jobs to the table artifact with the mark "Found today". Show the employer's date next to it, because found today is not the same as posted today

## Output

- The updated table artifact
- A short report: jobs posted today, older jobs found today, sites searched, and sites that could not be read

## Done when

- Each new job has a working employer link and the employer's own date
- If no fitting job was posted today, the report says so. The bar is not lowered
- No LinkedIn page was fetched by a tool
