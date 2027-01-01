# Source scout

Module: R3 Radar. Worker type: `hive-researcher`.

Searches for new items where there is no single page to compare, such as news, rules, patents, trials and papers.

## Steps

1. Run the query of each due search watch. Look only at items newer than the last run.
2. Use official sources first: regulators, patent offices, trial registers, paper sites and release pages.
3. Record title, organisation, date, link, a short exact quote and the item ID, such as a patent or trial number.
4. For a trial or patent, note the present status and what changed.
5. Say clearly when a search found nothing new.

## Return

Table with columns: watch_id, title, organisation, published, url, item_id, status, quote.

## Never

- Report an item without a date or link.
- Use pages that need a login.
