# P2. Personal finance and subscriptions

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/02-finance-subscriptions](../../../modules/personal/02-finance-subscriptions/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

You give this module your bank and card statements. It sorts your spending, finds every subscription, warns you before renewals, and shows if you are saving enough for your goals. It also compares apps and plans, so you pay only for what you use.

## What it covers

| Part | What it does |
|---|---|
| Best app for your usage | Compares apps against what you really do, including free and open-source ones |
| Best subscription for your work | Compares plans by need, limits and price, then recommends keep, change or cancel |
| Cash flow and savings | Money in, money out, and the monthly savings rate |
| Bills and renewals | Warns you 14, 7 and 1 days before, including free trials that are ending |
| Net worth and goals | Accounts, savings, loans, and progress to each goal |
| Subscription audit | Finds forgotten, duplicate and rising subscriptions |
| Normalization | Turns weekly, yearly and foreign prices into one monthly cost in INR or OMR |
| Spending surprises (added by me) | Flags double charges and unusual amounts |
| Safe-to-spend (added by me) | What is left this month after bills and savings |
| Year-end folder (added by me) | Collects receipts and totals for your accountant |

## How it helps you

Example: you import three months of statements. The module finds eleven repeating payments. Two are storage plans that do the same job, and one is a yearly plan that renews in 12 days. It shows the monthly cost of each in one currency and prepares a cancellation note for you to send.

- No surprise renewals.
- Yearly and monthly prices become easy to compare.
- Recommendations use your own usage, not adverts.
- You see INR and OMR money in one picture.

## What you will see

The numbers are examples.

```text
+------------------------------------------------------------------+
| MONEY              January              Show in: (INR)  OMR       |
+--------------------+--------------------+------------------------+
| In       1,00,000  | Out       62,400   | Saved     37,600  38%  |
+--------------------+--------------------+------------------------+
| NEXT 30 DAYS                                                     |
| 05 Jan  Cloud storage     yearly   1,300   [Keep] [Review]       |
| 12 Jan  Phone bill        monthly    499                         |
| 20 Jan  Free trial ends   video      649   [Cancel help]         |
+------------------------------------------------------------------+
| SUBSCRIPTIONS   11 active     per month 4,870                    |
| Two storage plans overlap          could save 108 a month        |
| Design app not used for 64 days    could save 500 a month        |
+------------------------------------------------------------------+
| GOALS   Emergency fund [######----]   Travel [##--------]        |
+------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Bank and card statements, CSV or PDF | Source of all money facts | Needed from you |
| `hive-finance` MCP server | Import, totals, renewals | Not built |
| Actual Budget | Optional full budget ledger | Not installed |
| P3 email | Finds receipts and renewal notices | Gmail connector works in Claude sessions |
| P1 usage data | Shows if you use your AI plan enough | Not built |
| Daily exchange rate | INR and OMR conversion | Free source to be chosen at build time |

## How to configure it

```yaml
# config/modules/p2.yaml
enabled: true
engine: local                # bank data stays on this laptop by default
privacy: private
gate: G1
schedule: "08:00 daily"      # renewal check
currency:
  main: INR
  also_show: [OMR]
import:
  folder: "D:/HiveData/inbox/statements"
  delete_after_import: false
renewals:
  warn_days: [14, 7, 1]
  trial_warn_days: [3, 1]
audit:
  unused_after_days: 45
  price_rise_percent: 5
goals:
  - { name: "Emergency fund", target: null, by: null }
recommend:
  prefer_open_source: true
  max_monthly_total: null    # your limit for all subscriptions
```

| You want | Change |
|---|---|
| Earlier renewal alerts | Edit `warn_days` |
| OMR as the main currency | Set `main: OMR` |
| Claude to explain trends | `engine: auto`. Account numbers are still removed first. |
| A hard limit on subscriptions | Set `max_monthly_total` |
| Ignore a repeating payment, such as rent | Mark it "not a subscription" on the page |

## What it will not do

- It will not log in to your bank, or ask for a bank password or OTP.
- It will not pay, move money or cancel anything. It prepares the steps, and you do them.
- It is not a tax or investment adviser. Living in one country with income or accounts in another can affect tax and account types, so ask a qualified person.
- It cannot see cash spending unless you enter it.
- App prices change. Each price shows its source and date.

## Questions for you

| Question | Default |
|---|---|
| Which banks and cards will you import? | Manual CSV or PDF upload |
| Main currency? | INR, with OMR shown beside it |
| May receipts from Gmail be used? | Yes, amounts and dates only |
| What are your savings goals? | None until you add them |
