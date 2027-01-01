# W1. Meeting Strategist

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/01-meeting-strategist](../../../modules/work/01-meeting-strategist/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This helper looks after a meeting from start to finish. Before the meeting it prepares a one-page brief and an agenda. During the meeting it listens, if everyone agrees, and writes down decisions and actions. After the meeting it drafts the follow-up and reminds you about open promises.

## What it covers

| Part | What it does | From |
|---|---|---|
| Before the meeting | Collects who is coming, past meetings, open actions and recent company news into one brief | Your list |
| Agenda | Drafts an agenda with a goal, time for each topic and the decision needed | Your list |
| Contents and material | Prepares talking points, likely questions, and a list of files to bring | Your list |
| Live decision logging | Writes down each decision with who agreed and the exact words used | Your list |
| Live action logging | Writes down task, owner and due date, and marks missing owners | Your list |
| Follow-up helper | Drafts the summary mail, tracks actions and nudges you | Your list |
| Meeting strategy | Suggests your goal, your fallback position and points to avoid | Your list ("strategist") |
| Consent reminder | Asks you to confirm consent before recording starts | Added by me |
| "Is this meeting needed?" check | Suggests a short message instead when there is no decision to make | Added by me |
| Promise tracker | Keeps what other people promised you, not only what you promised | Added by me |

## How it helps you

Example: you have a client call at 11:00. At 10:30 the brief is ready. It shows that the client is waiting for a pilot report you promised two weeks ago, and that the last meeting ended without a decision on hardware. During the call, the tool logs "Pilot extended to March, agreed by both sides". Ten minutes after the call, a follow-up mail is waiting for your approval.

- You walk in prepared, without searching old mail.
- You can listen instead of typing notes.
- Fewer promises are forgotten on either side.
- Important decisions go to the [Decision Journal](../03-decision-journal/README.md) without retyping.

## What you will see

The names and numbers are examples.

```text
+--------------------------------------------------------------------+
| MEETING  Client pilot review          Today 11:00      [Start]     |
| [Before]  During   After                                           |
+-----------------------------------+--------------------------------+
| GOAL                              | OPEN FROM LAST TIME            |
| Agree the pilot end date          | ! Pilot report (you, late)     |
|                                   | - Site list (client)           |
| AGENDA                            |                                |
| 11:00 Results so far     10 min   | LIKELY QUESTIONS               |
| 11:10 Open problems      10 min   | - How accurate is it at night? |
| 11:20 Decide end date    15 min   | - Who supports it after March? |
+-----------------------------------+--------------------------------+
| Consent to record: ( ) not asked  ( ) everyone agreed  ( ) no      |
+--------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Hive core (Phase 0) | Jobs, approvals, memory and checks | Not built |
| Calendar access | To know the time, title and people | Google Calendar connector needs your authorization |
| Email facts from P3 | To find related promises | P3 is not built |
| Microphone or meeting audio | Live notes | Needs a test on your laptop |
| faster-whisper or Meetily | Local speech to text | Not installed |
| Consent from everyone in the call | Recording rules differ by country and company | You confirm each time |
| Permission from your employer | Meeting content is work data | Question 3 in the [open questions](../../00-foundation/14-sources-and-open-questions.md) |

## How to configure it

```yaml
# config/modules/w1.yaml
enabled: true
engine: local              # stays local until your employer question is answered
privacy: work
gate: G1                   # G2 for client meetings
brief:
  minutes_before: 30
  max_length: one_page
  include: [people, last_meeting, open_actions, news]
live:
  recording: ask           # ask or never
  keep_audio_days: 0       # 0 deletes audio after the transcript is checked
  languages: [en, ta]      # assumed, please correct
  show_live_actions: true
follow_up:
  draft_mail: true
  nudge_after_days: 3
skip_meetings_named: ["Lunch", "Focus time"]
approval: { A0: auto, A1: auto, A2: ask, A3: ask }
```

| You want | Change |
|---|---|
| No recording at all | `live.recording: never`. You can still type or paste notes. |
| A brief the evening before | `brief.minutes_before: 900` |
| Keep audio for a week | `live.keep_audio_days: 7` |
| A shorter follow-up mail | Say "keep follow-ups under 8 lines" and approve the change |
| Skip some meetings | Add their names to `skip_meetings_named` |

## What it will not do

- It will not record until you confirm that everyone agreed.
- It will not join a call as a hidden participant.
- It will not send the follow-up mail without your approval.
- It will make mistakes with names, accents, noise and people talking over each other. Unclear parts are marked, and you correct them.
- It may not know who is speaking. Speaker names are suggestions until you confirm them.
- Live notes run on a small local model, so they can lag behind the talk. The final version is made after the meeting.

## Questions for you

| Question | Default until you answer |
|---|---|
| Which meeting apps do you use (Meet, Teams, Zoom, in person)? | Record from the laptop's audio |
| Which languages are spoken in your meetings? | English and Tamil |
| Does your company allow recordings and transcripts? | No recording, typed notes only |
| Should audio be deleted after the transcript? | Yes |
