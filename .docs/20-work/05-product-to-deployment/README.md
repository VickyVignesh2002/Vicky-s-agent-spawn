# W5. Product to Deployment

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/05-product-to-deployment](../../../modules/work/05-product-to-deployment/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This helper connects what you build with the people who need it. First it checks whether a product is really ready. Then it finds the best matching leads, helps you contact them, prepares the offer, and guides the sale up to installation and handover. It never offers something that is not ready.

## What it covers

| Part | What it does | From |
|---|---|---|
| Product status check | Reads releases, open problems and tests, and says what is ready | Your list |
| Find the correct lead | Matches ready features to leads from [W2](../02-lead-researcher/README.md) | Your list |
| Contact them | Drafts a message for each lead and waits for your approval | Your list |
| Sell the product | Prepares demo notes, proposal, price options and next steps | Your list |
| Deployment | Checklist for hardware, network, access, tests and go-live | Your list ("to deployment") |
| Readiness label | Ready, pilot only, or not ready, with reasons | Added by me |
| Promise guard | Blocks claims about features that are not ready | Added by me |
| Site survey form | Collects what the customer already has | Added by me |
| Handover pack | Guide, contacts, support plan and open points | Added by me |
| Feedback loop | Sends customer problems back as draft issues | Added by me |

## How it helps you

Example: you ask "Who can we offer the camera safety product to this month?" The module checks the repository. It says "pilot only", because one alert test is still failing. It then shows three leads that are suitable for a pilot, not for a full rollout. The draft message offers a pilot and does not mention the unfinished feature.

- Sales messages match what the product can really do.
- You do not lose a good lead between build, sale and installation.
- The same checklist is used for each customer site, so fewer things are forgotten.
- Problems found on site come back to the product as clear issues.

## What you will see

The products and numbers are examples.

```text
+---------------------------------------------------------------------+
| PRODUCT TO DEPLOYMENT                                               |
| Product: Camera Safety     Status: PILOT ONLY     Checked: today    |
+---------------------------------------------------------------------+
| Ready       : live view, zone alerts, daily report                  |
| Not ready   : night mode (1 failing test, 3 open issues)            |
+----------+----------+-----------+-----------+------------+----------+
| MATCHED  | CONTACT  | DEMO      | PROPOSAL  | DEPLOYING  | HANDOVER |
|   3      |   2      |   1       |   1       |   0        |   1      |
+----------+----------+-----------+-----------+------------+----------+
| Example Metals: match 78, needs zone alerts, has cameras            |
| [See reasons]  [Draft message]  [Draft proposal]                    |
+---------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| A product list | To know what can be sold | Empty, question 9 in the [open questions](../../00-foundation/14-sources-and-open-questions.md) |
| Repository or release information | To check the real status | GitHub sign-in works for your account. Access to company repositories is not confirmed. |
| W2 leads | Source of matched customers | Not built |
| W1 meetings | Demo and client meeting notes | Not built |
| W3 decisions | Go or no-go records | Not built |
| W4 and W6 | Rival facts, legal and compliance points | Not built |
| Permission from your employer | Product plans and client data are work data | Not confirmed |

Because it uses several other modules, this one is planned last in Phase 3.

## How to configure it

```yaml
# config/modules/w5.yaml
enabled: true
engine: local                 # until your employer allows Claude for work data
privacy: work
gate: G2                      # G3 for proposals
products:                     # please fill in
  - name: ""
    repository: ""            # owner/name, or empty for a manual status
    status_source: github     # github or manual
readiness:
  ready_when:
    tests_pass: true
    open_critical_issues: 0
    release_exists: true
    user_guide_exists: true
  pilot_when:
    open_critical_issues_max: 1
matching:
  min_lead_score: 60
  max_leads_per_run: 10
messages:
  mention_only: ready         # cannot be switched off
proposal:
  valid_days: 30
  price_source: manual        # you enter approved prices
approval: { A0: auto, A1: auto, A2: ask, A3: ask }
```

| You want | Change |
|---|---|
| Add a product | Add a block under `products` |
| Stricter readiness | Add a rule under `ready_when` |
| Status typed by hand | `status_source: manual` |
| Only very good matches | Raise `min_lead_score` |
| A longer offer | Change `valid_days` |

## What it will not do

- It will not contact anyone without your approval of that exact message.
- It will not promise features, dates or results that the status check does not support.
- It will not sign, accept or send a contract by itself.
- It will not install anything on a customer's system. It gives you the checklist and records the results.
- A passing test shows that the test passed. It does not prove that the product will work at a new site.
- It cannot see verbal agreements unless they are written down or come from W1.

## Questions for you

| Question | Default until you answer |
|---|---|
| Which products do you want to sell, and do they belong to your employer? | None. Demo data only. |
| Who may approve prices and offers at your company? | Only drafts are made |
| Where is the real status kept (GitHub, Jira, a sheet)? | GitHub, or typed by hand |
| Do most customers need an on-site installation? | Yes, based on your current role |
