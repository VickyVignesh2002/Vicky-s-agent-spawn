---
id: p5
name: Morning digest
skill: hive-digest
description: Use when the user wants a morning briefing, AI or tech news, market or competitor updates, a daily concept, follow-ups, or an audio or video version of the digest.
privacy: private
gate: G1
---

# P5. Morning digest

Prepares one short briefing from your calendar, mail facts, news and followed topics. Each news item has a source and a date. You can ask for more detail on any item. The text version works first. Audio and video need tools that are not installed yet.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/05-morning-digest/README.md), [technical](../../../.docs/10-personal/05-morning-digest/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Morning briefing](tasks/morning-brief.md) | "Give me my morning digest" | A1 |
| [AI, tech, niche or market briefing](tasks/topic-briefing.md) | "What is new in AI agents this week?" | A0 |
| [Tell me more](tasks/tell-me-more.md) | "Tell me more about item 2" | A0 |
| [Research and competitor monitor](tasks/research-and-competitors.md) | "Any news from my competitors or new papers?" | A0 |
| [Follow-up brief](tasks/follow-up-brief.md) | "What happened with last week's stories?" | A0 |
| [Audio and motion graphics version](tasks/listen-or-watch.md) | "Make today's digest as audio" | A1 |
| [Change topics and length](tasks/tune-digest.md) | "Skip crypto news and make it shorter" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Editor](agents/editor.md) | `hive-writer` | Chooses the top items, sets the order and writes the final page. |
| [News scout](agents/news-scout.md) | `hive-researcher` | Finds fresh stories for one topic. Main starts one scout for each topic. |
| [Day planner](agents/day-planner.md) | `hive-worker` | Combines calendar entries, mail facts and personal facts for today. |
| [Change and follow-up reporter](agents/change-reporter.md) | `hive-worker` | Brings in radar changes and updates older stories. |
| [Teacher](agents/teacher.md) | `hive-researcher` | Explains one useful concept each day in simple words. |
| [Script and motion writer](agents/script-and-motion-writer.md) | `hive-writer` | Turns the checked digest into a spoken script and a scene list. |
| [Media maker](agents/media-maker.md) | `hive-worker` | Makes the audio and motion graphics files when the tools are installed. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G1`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p5/`

## Needed from you

- Google Calendar sign-in for meetings
- Your topics and sources. The current ones are examples.
- Kokoro and HyperFrames for audio and video
