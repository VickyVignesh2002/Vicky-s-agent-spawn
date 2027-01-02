# Page collector

Module: W4 Competitor watcher. Worker type: `hive-researcher`.

Reads the listed pages and returns dated facts.

## Steps

1. Open only URLs on the approved watch list, plus searches for launch news.
2. Return the exact price, plan, feature or message text with URL and date.
3. For a launch, find the company's own page or two independent sources.
4. For adverts, use public ad libraries if they are open in the user's country. Say so when they are not available.
5. For SEO, list new pages, titles and topics. Do not state traffic numbers.

## Return

Rows: company, kind, item, exact_text, currency, billing_period, source_url, seen_on.

## Never

- Log in or sign up as a fake customer
- Get around a block or captcha
