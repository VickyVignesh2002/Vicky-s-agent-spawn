# P5. Morning digest

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/05-morning-digest](../../../modules/personal/05-morning-digest/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

Before you start work, this module prepares one short briefing. It covers your calendar, your mail, AI news and the topics you follow. You can read it, listen to it, or watch a short motion graphics version. If something interests you, you ask, and it goes deeper.

## What it covers

| Part | What it does |
|---|---|
| Calendar | Today's meetings, clashes and what to prepare |
| Inboxes | Mail that needs you, from P3 |
| Chats | Only chats with a permitted connection. See the limits below. |
| External feeds | News sites, blogs, release pages and papers you choose |
| AI updates | New models, tools, papers and price changes |
| Tech, niche and market briefings | One section for each of your topics |
| Research and competitor monitoring | Changes found by the radar (R3) |
| Visual and audio explanation | Charts, a spoken version and short motion graphics |
| Interactive | "Tell me more", "Is this true?", "Save this", "Skip this topic" |
| Knowledge brief | One concept each day, explained simply, linked to the news |
| Follow-up briefs | What happened to a story or task from earlier days |
| Personal agent team | One agent for each section, working at the same time |
| Money and project facts (added by me) | Renewals from P2, project status from P1, watchlist facts from P9 |
| Evening recap (added by me) | Optional two-minute summary of what is open |

## How it helps you

Example: at 7:00 the digest is ready. It is a 6-minute audio with three key points first. One point says a model you use has a new version. You say "tell me more", and it opens the release notes, explains what changed, and notes what it could mean for your project.

- You start the day knowing what matters.
- You can listen on the way to the site.
- News comes with sources and dates.
- It learns what you skip and what you open.

## What you will see

The numbers are examples.

```text
+------------------------------------------------------------------+
| MORNING DIGEST     Fri 1 Jan      [Read] [Listen 6:10] [Watch]   |
+------------------------------------------------------------------+
| TOP 3                                                            |
| 1. Meeting at 10:00 needs the test numbers          [Prepare]    |
| 2. New version of a model you use     2 sources     [More]       |
| 3. Storage plan renews in 5 days                    [Open]       |
+------------------------------------------------------------------+
| AI NEWS 4 | TECH 3 | MARKET 2 | RADAR 2 | PAPERS 1 | FOLLOW-UP 2 |
+------------------------------------------------------------------+
| ONE IDEA   What "active parameters" means, in 60 seconds         |
+------------------------------------------------------------------+
| Ask about today:  [ Is item 2 useful for my laptop?      ] [Ask] |
+------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| R3 radar and the shared collector | Feeds and change alerts | Not built. A simple feed reader comes first. |
| P3 email | Mail facts | Not built |
| Google Calendar connector | Meetings | You must authorize it |
| Kokoro | Spoken version | Not installed |
| HyperFrames and FFmpeg | Motion graphics | FFmpeg is installed, HyperFrames is not |
| Your topic list | Relevance | Needed from you |

## How to configure it

```yaml
# config/modules/p5.yaml
enabled: true
engine: auto
gate: G1                     # G2 for the top 3 news items
schedule: "07:00 daily"
length:
  read_minutes: 4
  audio_minutes: 6
sections: [top3, calendar, mail, ai_news, tech, market, radar, papers, one_idea, follow_up]
topics:
  - { name: "AI models and agents", weight: 3 }
  - { name: "Computer vision", weight: 2 }
  - { name: "Industrial safety AI", weight: 2 }
sources: { add: [], block: [] }
audio: { enabled: true, voice: default, speed: 1.0 }
video: { enabled: false, max_seconds: 90 }
budget: { claude_tokens_per_run: 15000 }
```

| You want | Change |
|---|---|
| A shorter digest | Lower `read_minutes` |
| No market news | Remove `market` from `sections` |
| Video each day | `video.enabled: true`. Rendering takes laptop time. |
| A different time on weekends | Add a second schedule in Settings |
| No Claude use | `engine: local`. Explanations will be simpler. |

The topics above are examples. Change them freely.

## What it will not do

- It will not show news without a source and date.
- It will not read Telegram chats with AI. Telegram's terms limit that. Other chat apps are added only when an allowed connection exists.
- It will not run if the laptop is off. It is prepared once when the laptop starts.
- It will not give buy or sell advice. Stock items are facts from P9.
- It will not copy full articles. It gives a short summary and a link.

## Questions for you

| Question | Default |
|---|---|
| When do you start work? | Digest ready at 07:00, local time |
| Which topics and sources matter most? | The three topics above |
| Which chat apps do you need? | None at first |
| English only, or Tamil audio too? | English. Tamil needs a test of available free voices. |
