# W3. Decision Journal

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/03-decision-journal](../../../modules/work/03-decision-journal/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This helper remembers why you decided something. It picks up decisions from your coding sessions, meetings and notes, and writes each one in a short standard form. Later it asks what really happened, so you can learn which kinds of decisions you judge well and which you do not.

An ADR is an "architecture decision record": a short note with the problem, the options, the choice and the results.

## What it covers

| Part | What it does | From |
|---|---|---|
| Capture | Saves architectural, strategic and operational choices | Your list |
| Automatic ADR extraction | Finds decisions in Claude Code sessions, Git history and meeting notes | Your list |
| End-of-session sweeps | Checks each finished session for decisions that were not written down | Your list |
| Validation | Checks that the problem, options, reasons and owner are present | Your list |
| Bias and blind-spot audit | Looks for one-sided evidence, missing options and ignored risks | Your list |
| Quality control | Gives each record a completeness score and finds decisions that conflict | Your list |
| Probability calibration | Compares how sure you were with what happened | Your list |
| Post-mortem review | Reviews the result after weeks or months | Your list |
| Enterprise audit trail | Keeps a linked history in which changes can be detected | Your list |
| "What would change my mind" | Saves the sign that should make you look again | Added by me |
| Decision search | Answers "why did we choose this?" with the original words | Added by me |
| Reversal cost | Marks if a decision is easy or hard to undo | Added by me |

## How it helps you

Example: you spend an evening choosing between two databases. When the session ends, a draft record is waiting. It lists both options, your reason and your estimate: "80% sure this will be fast enough". Three months later it asks for the result. After many such reviews you may learn that your speed estimates are usually right, but your time estimates are not.

- You do not argue about the same choice twice.
- New team members can see the reasons.
- You learn from results, not from memory.
- Clear records are ready when a client or manager asks.

## What you will see

The records and numbers are examples.

```text
+--------------------------------------------------------------------+
| DECISIONS        [Search: why did we choose...]       [New]        |
+------+--------------------------------+-------+---------+----------+
| No.  | Decision                       | Sure  | Review  | State    |
+------+--------------------------------+-------+---------+----------+
| 014  | Use LanceDB for module memory  |  75%  | 1 Apr   | Accepted |
| 013  | Keep local-first design        |  90%  | 1 Mar   | Accepted |
| 012  | Weekly client reports          |  60%  | Due now | Review   |
+------+--------------------------------+-------+---------+----------+
| FOUND IN YOUR LAST SESSION: 2 possible decisions  [Look]           |
| Calibration: when you say 80%, you are right about 65% of the time |
+--------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Hive core | Jobs, memory, checks | Not built |
| Claude Code session files on this laptop | To find decisions | Present in your Claude folder. You choose which projects are read. |
| Git history | To find architectural changes | Git is installed |
| W1 meeting records | To receive decisions from meetings | Not built |
| A session-end hook in Claude Code | To start the sweep | Proposed. Needs your approval, because it changes your settings. |
| Your own reviews | Only you know what really happened | Needed for calibration |

## How to configure it

```yaml
# config/modules/w3.yaml
enabled: true
engine: local
privacy: work
gate: G1                      # G2 for hard-to-undo decisions
capture:
  from_sessions: ask          # ask, auto_draft or off
  projects: ["."]
  from_git: true
  from_meetings: true
sweep:
  on_session_end: false       # turn on after you approve the hook
  daily_backup_time: "21:30"
records:
  folder: "docs/decisions"    # inside each project
  template: short             # short or full
review:
  default_after_days: 90
  remind: weekly
calibration:
  ask_probability: true
  min_reviews_for_chart: 20
audit_trail: true
approval: { A0: auto, A1: auto, A2: ask, A3: ask }
```

| You want | Change |
|---|---|
| Records only when you ask | `from_sessions: off` and `from_git: false` |
| Add another project | Add its path to `projects` |
| Skip the percentages | `ask_probability: false` |
| Faster reviews | Lower `default_after_days` |
| A longer record | `template: full` |

## What it will not do

- It will not save a decision as accepted until you confirm it. It only makes drafts.
- It will not read projects that you did not list.
- It cannot know your real reasons if they were never written or said. It asks instead of inventing them.
- Calibration needs about 20 reviewed decisions before it means anything.
- A good result can come from a bad decision, and the reverse. Reviews look at both the process and the result.
- The audit trail shows if a record was changed. It is not a certified compliance product.

## Questions for you

| Question | Default until you answer |
|---|---|
| Which projects may it read? | Only this one |
| May it add a session-end hook to Claude Code? | No. A daily sweep is used instead. |
| Should records be saved inside each project's Git repository? | Yes for your own projects, no for client projects |
| Do you want personal decisions here too? | No, work and projects only |
