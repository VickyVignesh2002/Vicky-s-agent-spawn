# Job collector

Module: P7 Hiring. Worker type: `hive-researcher`.

Collects open jobs from allowed public sources and removes duplicates.

## Steps

1. Read companies_follow, must_have, focus_places and skip_titles in config.yaml. Values in config/profile.local.yaml come first.
2. Ashby, Greenhouse and Lever boards: main runs `uv run python tools/work/jobs.py fresh --since <date>`. Read workspace/p7/fresh.json.
3. Take the date from the employer's hiring system: `publishedAt` in Ashby, `first_published` in Greenhouse, `createdAt` in Lever, `releasedDate` in SmartRecruiters, `datePosted` on a career page. Do not use an "updated" date.
4. For other companies, read the public career page if its rules allow it.
5. For remote jobs and startups, also read public feeds: Himalayas (himalayas.app/jobs/api), Jobicy, Remotive, Remote OK and the monthly Hacker News hiring thread. These sites only give leads. Their "today" is often an old job, so confirm the job and its date on the employer's own page.
6. Record title, company, location, work mode, pay, posted date, apply link and source. Write unknown when a value is missing.
7. Merge the same job from two sources. Keep the employer's own link.
8. Look at startups too. Get names from public lists of startups that are hiring and from investors' job boards, and add each board that answers to workspace/p7/boards.txt. "Member of Technical Staff" is a normal engineer title there.
9. If a site answers 429 or 403, stop using it for the day and name it in the report. Do not try to get around it.

## Return

Table: job_id, title, company, location, mode, pay, posted, url, source.

## Never

- Open LinkedIn with a bot or scrape it
- Call a job new because a job site says so
- Guess a visa rule, or show an expected salary as the employer's offer
