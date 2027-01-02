# P7. Hiring

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/07-hiring](../../../modules/personal/07-hiring/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This is your personal job search team. It will learn your real experience, look for openings that fit your terms, and explain why each one fits or does not. It prepares a truthful resume version and helps you practise. When you get an offer, it helps you compare and then plan your first 90 days.

## What it covers

| Part | What it does |
|---|---|
| Know you | Builds a verified fact list from your website and resume |
| Hiring signal analysis | Looks for signs that a company is growing or hiring soon, such as new roles, funding, launches or new offices |
| Find openings | Checks public job boards, company career pages, job alert emails and links you paste |
| Match to your terms | Scores each job with visible weights, and applies your must-have rules first |
| Find a recognisable employer | Shows evidence of reputation, such as products, customers, funding and engineering work |
| Help you apply | Prepares a resume version, a cover note and answers for your approval |
| Help you get selected | Prepares company notes and mock interviews with P8 |
| Help you join | Compares offers, tracks documents and builds a 90-day plan |
| Added by me: scam check | Flags fake recruiters, fees, and requests for ID too early |
| Added by me: application tracker | Shows each application, next step and follow-up date |
| Added by me: skill gaps | Counts skills that good-fit jobs ask for and you have not shown |

## How it helps you

Example: on Monday you see six jobs, not sixty. The card for the top one shows which parts of your experience it matches. It also shows one gap, and that the salary is not stated. You ask for an application pack, change one line and submit it.

- Less time reading jobs that break your terms.
- Every resume line can be traced to something you really did.
- You can see why a job scored well, and change the weights.
- Follow-ups and deadlines are not forgotten.

### Your starting profile

Your real career facts are private. They stay in `workspace/p7/` on your laptop and are not in this repository.

## What you will see

The jobs and numbers below are examples.

```text
+----------------------------------------------------------------+
| HIRING       New 6    Applied 3    Interviews 1    Offers 0    |
+----------------------------------------------------------------+
| 86  AI Engineer                       Example Co     Remote    |
|     Fits: client work, agents, RAG    Gap: Kubernetes          |
|     Salary: not stated                Posted: 2 days ago       |
|     [Why this score]  [Prepare pack]  [Skip]                   |
| 74  Senior AI Engineer                Sample Ltd     On-site   |
|     Fits: vision, on-premise AI       Gap: 5 years asked       |
+----------------------------------------------------------------+
| FOLLOW UP:  Example Three, no reply for 8 days   [Draft note]  |
+----------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Your target roles, countries and salary | Scoring needs your terms | Missing |
| Your full fact list | To keep every application truthful | Draft from your website. You confirm it. |
| Greenhouse, Lever and Ashby job boards | Public openings from companies that use them | Public read access described in their documents |
| Adzuna API | Wider job search | Needs a free key. Country coverage must be checked. |
| P3 email | Reads job alerts and recruiter mail | Not built |
| P8 interview module | Mock interviews | Not built |
| R2 and W4 style research | Company checks | Not built |

## How to configure it

```yaml
# config/modules/p7.yaml
enabled: true
engine: auto
gate: G3                    # applications get the strictest check
schedule: "08:00 Mon-Fri"
privacy: private
must_have:
  countries: []             # empty means no country filter
  minimum_salary: null
  work_mode: [on-site, hybrid, remote]
  visa_support: null        # true, false or null for not important
weights:                    # must total 100
  skills: 35
  role_type: 20
  growth_and_brand: 15
  pay: 15
  location: 10
  freshness: 5
companies_follow: []
companies_avoid: []
show_minimum_score: 65
follow_up_after_days: 7
approval:
  A2: ask                   # applying and messaging
```

| You want | Change |
|---|---|
| Famous companies first | Raise `growth_and_brand` |
| Only remote jobs | `work_mode: [remote]` |
| Fewer results | Raise `show_minimum_score` |
| Leave out a company | Add it to `companies_avoid` |
| Follow a company | Add it to `companies_follow` |

## What it will not do

- It will not apply or message anyone without your approval.
- It will not use bots on LinkedIn. It reads alert emails you already receive and links you paste.
- It will not invent skills, dates, titles or numbers.
- It cannot promise an interview or job.
- It does not give legal or visa advice. Check those with the employer or an official source.
- It will not contact anyone you work with, or your references.

## Questions for you

| Question | Default |
|---|---|
| Which 3 to 5 job titles do you want? | Empty. Set in your local profile. |
| Minimum pay and currency? | Show all, and mark pay as unknown |
| Which countries? | No filter |
| How urgent is the search? | Not urgent |
