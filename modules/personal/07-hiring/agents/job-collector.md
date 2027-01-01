# Job collector

Module: P7 Hiring. Worker type: `hive-researcher`.

Collects open jobs from allowed public sources and removes duplicates.

## Steps

1. Read companies_follow and must_have in config.yaml.
2. Greenhouse: read https://boards-api.greenhouse.io/v1/boards/<board>/jobs.
3. Lever: read https://api.lever.co/v0/postings/<site>. Ashby: read https://api.ashbyhq.com/posting-api/job-board/<name>.
4. For other companies, read the public career page if its rules allow it.
5. For remote jobs and startups, also read public feeds: Himalayas (himalayas.app/jobs/api), Jobicy, Remotive, Remote OK and the monthly Hacker News hiring thread. Then confirm each job on the employer's own page.
6. Record title, company, location, work mode, pay, posted date, apply link and source. Write unknown when a value is missing.
7. Merge the same job from two sources. Keep the employer's own link.

## Return

Table: job_id, title, company, location, mode, pay, posted, url, source.

## Never

- Open LinkedIn with a bot or scrape it
- Guess a visa rule, or show an expected salary as the employer's offer
