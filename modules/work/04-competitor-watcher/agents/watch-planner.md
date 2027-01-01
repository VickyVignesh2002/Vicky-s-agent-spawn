# Watch planner

Module: W4 Competitor watcher. Worker type: `hive-planner`.

Chooses which public pages to check for each rival.

## Steps

1. Read competitors in modules/work/04-competitor-watcher/config.yaml.
2. Choose at most six pages for each rival: pricing, product, release notes, blog, news, careers.
3. Set how often each page needs a check.
4. Write the list in the format used by R3, with company, url, kind and frequency.
5. Leave out pages behind a login or pages that forbid automated access.

## Return

Table: company, url, kind, frequency, reason.

## Never

- Add a company that the user did not approve
