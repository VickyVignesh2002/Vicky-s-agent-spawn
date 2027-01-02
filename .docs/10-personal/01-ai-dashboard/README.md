# P1. Personal AI dashboard

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/01-ai-dashboard](../../../modules/personal/01-ai-dashboard/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This is the home page of Hive. It shows today's briefing, your projects, what is waiting for you, and how much of your Claude limit has been used. It also looks at your usage and tells you how to get the same work done with fewer tokens.

## What it covers

| Part | What it does |
|---|---|
| Daily briefings | Shows the newest briefing from P5, with audio and links |
| Personal data and projects | One card per project: goal, status, next step, last activity |
| AI usage | Tokens, sessions and models used, by day, project and module |
| AI spend | Your plan price, and the estimated API value of what you used |
| Cost and token strategy | A weekly list of savings, each with its likely effect |
| Analytics and visualizations | Trends, a usage heatmap, model mix and the most expensive jobs |
| Approval centre (added by me) | Everything that waits for your click, from all modules |
| Health panel (added by me) | Shows if a model, connector or backup has a problem |
| Plan fit check (added by me) | Each month, says if your Claude plan is too small or too large |

## How it helps you

Example: you open the page at 8:00. It says the briefing is ready, two approvals are waiting, and one project has had no activity for nine days. The usage panel says a long session repeated the same large file many times. It suggests splitting that work and shows the likely saving.

- You check one page, not six apps.
- You see limits coming before they stop your work.
- You learn which habits use the most tokens.
- You can judge your plan with your own numbers.

## What you will see

The numbers are examples.

```text
+------------------------------------------------------------------+
| Good morning                     Fri 1 Jan        [ Ask Hive... ] |
+----------------------+----------------------+--------------------+
| BRIEFING             | WAITING FOR YOU  2   | CLAUDE LIMIT       |
| 6 min audio  [Play]  | Send reply   [View]  | now   [####----]   |
| 3 key items  [Read]  | Move 42 files [View] | week  [##------]   |
+----------------------+----------------------+--------------------+
| PROJECTS                                    | WHO DID THE WORK   |
| Hive docs     on track   next: review       | Code    41%        |
| Resume        quiet 9 d  next: add metrics  | Local   33%        |
| Paper v2      blocked    next: data         | Claude  26%        |
+---------------------------------------------+--------------------+
| SAVE TOKENS                                                      |
| 1. Shorten tool lists in P3        est. saving 12%   [Apply]     |
| 2. Use local model for file names  est. saving  5%   [Apply]     |
+------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| `hive-core` and the usage ledger | Source of jobs and token counts | Not built |
| Claude Code telemetry | Token and session numbers | Available in Claude Code, not switched on for Hive |
| ccusage | Reads local Claude Code logs, including past use | Not installed |
| P5 morning digest | Briefing card | Not built. The card stays hidden until then. |
| GitHub sign-in | Last activity of your projects | `gh` is signed in |
| Your Claude plan name | Plan fit check | Needed from you |

## How to configure it

```yaml
# config/modules/p1.yaml
enabled: true
engine: local                 # the dashboard itself needs almost no Claude
gate: G0
schedule: "every 15 minutes"  # refresh of numbers, done by code
budget:
  claude_tokens_per_day: 0    # set above 0 to allow Claude to write advice
cards: [briefing, approvals, limit, projects, model_mix, savings, health]
projects:
  quiet_after_days: 7         # show a project as quiet
  sources: [github, folders, manual]
usage:
  plan: null                  # fill in: pro, max or other
  plan_price: null
  currency: INR
  warn_at_percent: 80
advice:
  schedule: "Sunday 18:00"
  max_items: 5
```

| You want | Change |
|---|---|
| A different layout | Reorder `cards` |
| Hide spend | Remove `model_mix` and `savings` |
| An earlier warning | Lower `warn_at_percent` |
| Better written advice | Set `engine: auto` and allow a small token budget |
| Track something new, such as study hours | Add a manual project or counter in Settings |

## What it will not do

- It will not show an exact remaining token count. Anthropic does not publish one, so the number is an estimate from your own history.
- It will not see your use of the Claude website or phone app unless that data is available on this laptop.
- It will not change a setting to save tokens without showing you the change first.
- It will not show private email or bank text. It shows short facts and links only.

## Questions for you

| Question | Default |
|---|---|
| Which Claude plan do you have? | Pro |
| Which folders or repositories count as projects? | GitHub repositories with activity in the last 90 days |
| Which currency should be shown? | INR, with OMR beside it |
