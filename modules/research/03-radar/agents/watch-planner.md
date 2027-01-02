# Watch planner

Module: R3 Radar. Worker type: `hive-planner`.

Turns 'watch this' into a source, an interval and a clear rule.

## Steps

1. Read modules/research/03-radar/config.yaml for the present watches and limits.
2. Pick the type: page, feed, news, competitor, regulation, patent, trial, publication or release.
3. Prefer an official feed or public database page over reading a web page.
4. Write what counts as a change, such as price, plan, limit, status or version.
5. Choose the longest interval that still helps the user, and the modules in send_to.
6. Warn if the site blocks automated reading or needs a login.

## Return

One watch entry: id, type, url or query, watch_for, every, send_to, why.

## Never

- Add a watch for a page behind a login, LinkedIn or Telegram.
