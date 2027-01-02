# W4. Competitor Watcher

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/04-competitor-watcher](../../../modules/work/04-competitor-watcher/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This helper keeps an eye on the companies you compete with. It notices when a price, product page, message or advert changes. It tells you what changed, shows the old and new versions, and suggests what you could do about it.

## What it covers

| Part | What it does | From |
|---|---|---|
| Pricing and packaging tracking | Saves price pages and shows exactly what changed | Your list |
| Product and feature launch alerts | Watches release notes, blogs and news for launches | Your list |
| Messaging and market tracking | Notices new slogans, target customers and countries | Your list |
| Ads and creative intelligence | Looks at public ad libraries for themes and offers | Your list |
| SEO and content monitoring | Tracks new pages, topics and search visibility signals | Your list |
| Suggestion expert | Proposes a response, with effort and risk | Your list |
| Sales enablement and battlecards | Keeps a one-page "how to win" card for each rival | Your list |
| Market analysis and benchmarks | Compares features, prices and claims in one table | Your list |
| Noise filter | Ignores layout, date and cookie banner changes | Added by me |
| Evidence archive | Keeps a dated copy of each changed page | Added by me |
| "No action needed" answer | Says so when a change does not matter to you | Added by me |

## How it helps you

Example: a rival removes its lowest price plan on a Tuesday. On Wednesday morning you see one alert with the old and new tables side by side. It suggests telling small customers that your entry plan is still available. The battlecard is already updated as a draft, so your next call uses the right facts.

- You hear about changes early, without checking websites yourself.
- Each alert has proof, so you can trust it in a client meeting.
- One short weekly summary replaces many small notices.
- Your sales notes stay up to date.

## What you will see

The companies and numbers are examples.

```text
+---------------------------------------------------------------------+
| COMPETITORS   Watching 4 companies, 31 pages      [Add] [Battlecards]|
+----------+-----------+--------------------------------+-------------+
| When     | Company   | Change                         | Importance  |
+----------+-----------+--------------------------------+-------------+
| Today    | Rival A   | Starter plan removed           | High        |
| 2 days   | Rival B   | New page: "for factories"      | Medium      |
| 5 days   | Rival A   | New logo on home page          | Hidden      |
+----------+-----------+--------------------------------+-------------+
| Rival A, pricing    BEFORE: 3 plans    NOW: 2 plans                 |
| Suggested: keep your entry plan visible. Effort low. Risk low.      |
| [Compare pages]  [Update battlecard]  [Not important]               |
+---------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| R3 Radar | It does the actual watching, so pages are visited only once | Not built, planned in Phase 2 |
| A list of competitors | Nothing to watch without it | Empty, question 9 in the [open questions](../../00-foundation/14-sources-and-open-questions.md) |
| Your own product facts | To compare and suggest | From W5, not built |
| SearXNG and changedetection.io | Free search and change tracking | Not installed |
| Public ad libraries | Advert themes | Availability, country coverage and terms need a check before building |
| Your own search data | Real ranking numbers for your own site | Optional. Free tools cannot show a rival's true traffic. |

## How to configure it

```yaml
# config/modules/w4.yaml
enabled: true
engine: auto                  # competitor pages are public
privacy: public               # your own plans and prices are tagged work
gate: G2
competitors:                  # please fill in
  - name: ""
    website: ""
    watch: [pricing, product, blog, careers]
schedule:
  pricing: daily
  product_and_news: daily
  ads: weekly
  seo: weekly
alerts:
  send_now: [price_change, launch]
  weekly_summary: "Monday 08:00"
  min_importance: medium      # low, medium or high
battlecards:
  auto_draft: true
  recheck_after_days: 30
suggestions: 2                # ideas for each important change
approval: { A0: auto, A1: auto, A2: ask, A3: ask }
```

| You want | Change |
|---|---|
| Add a rival | Say "watch this company" with its website |
| Fewer alerts | `min_importance: high` |
| Only a weekly summary | Empty the `send_now` list |
| Stop following adverts | Remove the `ads` line |
| A faster check on one page | Set a schedule for that page in R3 |

## What it will not do

- It will not log in to rival products, create fake accounts or go around blocks.
- It will not read LinkedIn pages automatically. LinkedIn's agreement forbids it.
- It cannot see private prices, discounts or contract terms.
- It cannot know a rival's real revenue or traffic. Any estimate is labelled as an estimate.
- It will not claim to know why a rival made a change. Reasons are marked as inference.
- Battlecards must stay fair and true. Claims without a source are removed.

## Questions for you

| Question | Default until you answer |
|---|---|
| Who are your top three to five competitors? | The module suggests some, and you choose |
| What is your product, and what are you compared on? | Price, features, hosting and support |
| Should battlecards be shared with a team? | No, only you can see them |
| Which countries matter for adverts and prices? | Oman and India |
