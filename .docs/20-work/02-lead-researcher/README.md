# W2. Lead Researcher

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/02-lead-researcher](../../../modules/work/02-lead-researcher/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This helper finds companies that are likely to need what you sell. It checks the facts, gives each lead a score with reasons, and prepares you for the first call. It also drafts messages and price ideas, but you approve everything that goes to another person.

## What it covers

| Part | What it does | From |
|---|---|---|
| Source gathering | Collects companies from public websites, directories, news, tenders and events | Your list |
| ICP list building | Turns your ideal customer profile (ICP) into clear rules and builds a list that matches | Your list |
| Lead enrichment | Adds size, sector, location, technology clues and public business contacts | Your list |
| Verification | Checks each detail against its source and saves the date | Your list |
| Qualification and scoring | Scores fit, need, timing and reach, with a reason for each point | Your list |
| CRM profiling | Keeps one clean profile for each company and person | Your list |
| Pre-calling brief | One page before a call: who they are, likely problem, questions to ask | Your list |
| Strategist | Suggests which leads to contact first, and the best angle | Your list |
| Outreach drafting | Writes short, personal drafts based on real facts | Your list |
| Ongoing hygiene | Finds old, duplicate or missing data and repairs it | Your list |
| Pricing strategist | Suggests price ranges and packages, with assumptions shown | Your list |
| Client handling expert | Helps with objections, hard messages and next steps | Your list |
| Do-not-contact list | Blocks people who said no, across all modules | Added by me |
| Country reminder | Shows a note on cold email and personal data rules for the recipient's country | Added by me |
| Win and loss learning | Adjusts scoring from real results, with your approval | Added by me |

## How it helps you

Example: you write "Find manufacturers in Oman that may need camera-based safety checks". You get a list with a score for each company. The top lead has a high score because its own website mentions a new plant and a safety hiring post. Each of those facts has a link and a date. A call brief and a short draft mail are ready for review.

- Less time goes into searching and copying.
- You can see why a lead is good, so you can disagree with the score.
- Messages are based on facts, not on guesses.
- Old contacts do not pile up.

## What you will see

The companies and numbers are examples.

```text
+----------------------------------------------------------------------+
| LEADS    ICP: Factory safety, Oman          [New search] [Export]    |
+-------------------+-------+---------------------+---------+----------+
| Company           | Score | Why                 | Checked | Status   |
+-------------------+-------+---------------------+---------+----------+
| Example Metals    |  82   | New plant, hiring   | 2 days  | Brief OK |
| Example Foods     |  64   | Right size, no sign | 9 days  | Research |
| Example Cables    |  --   | Do not contact      | blocked | Closed   |
+-------------------+-------+---------------------+---------+----------+
| Example Metals: fit 30/35  need 25/30  timing 17/20  reach 10/15     |
| [Call brief]  [Draft mail]  [Price idea]  [Sources: 6]               |
+----------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Hive core and research engine R2 | Search, reading, checks | Not built |
| Your product and ICP | Nothing can be scored without them | Empty, question 9 in the [open questions](../../00-foundation/14-sources-and-open-questions.md) |
| W5 product status | To avoid selling what is not ready | Not built |
| W4 competitor notes | For battlecards and price context | Not built |
| SearXNG | Free web search | Not installed |
| Permission from your employer | Client data is work data | Not confirmed |
| Mail account for outreach | To send approved messages | Your choice |

## How to configure it

```yaml
# config/modules/w2.yaml
enabled: true
engine: local                # public research may use auto, see privacy below
privacy: work                # client notes stay local
public_research_engine: auto # only for public web pages
gate: G2
icp:
  sectors: []                # please fill in
  countries: []
  company_size: { min: null, max: null }
  must_have: []
  exclude: []
scoring:                     # must add up to 100
  fit: 35
  need: 30
  timing: 20
  reach: 15
  call_first_above: 70
outreach:
  tone: short and friendly
  max_words: 120
  max_drafts_per_day: 10
  follow_ups: 2
hygiene:
  recheck_after_days: 90
  archive_after_days: 365
approval: { A0: auto, A1: auto, A2: ask, A3: ask }
```

| You want | Change |
|---|---|
| A different kind of customer | Edit `icp`, or describe it in plain words |
| Timing to matter more | Raise `timing` and lower another score |
| Fewer messages | Lower `max_drafts_per_day` or `follow_ups` |
| Fresher data | Lower `recheck_after_days` |
| Never contact a company | Press **Do not contact** on its page |

## What it will not do

- It will not scrape or automate LinkedIn. LinkedIn's agreement forbids it. You can paste a link or a profile text that you opened yourself.
- It will not guess email addresses and present them as real.
- It will not send bulk mail. Each message needs your approval.
- It will not buy contact data, because that costs money.
- A score is an estimate. It does not mean the company wants to buy.
- Price ideas are a starting point. You check cost, margin and contract terms.
- Free sources miss many private companies, so the list will not be complete.

## Questions for you

| Question | Default until you answer |
|---|---|
| What do you sell, and to whom? | The module stays in demo mode |
| Are you selling for your employer or for yourself? | Not stated, so strict work rules apply |
| Which countries do you target? | Oman and India, as examples |
| Do you already use a CRM? | No. A simple local table is used. |
| Which mail address should send outreach? | None. Drafts only. |
