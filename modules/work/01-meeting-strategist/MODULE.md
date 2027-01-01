---
id: w1
name: Meeting strategist
skill: hive-meeting
description: Use when the user wants to prepare a meeting, write an agenda, log decisions and actions from notes, or draft a follow-up.
privacy: work
gate: G1
---

# W1. Meeting strategist

Prepares you before a meeting, logs decisions and actions from your notes during it, and helps you follow up. Until employer_allows_claude is Yes in config/profile.local.yaml, client text stays in files and goes only to local models through tools/models/ask.py --privacy work.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/20-work/01-meeting-strategist/README.md), [technical](../../../.docs/20-work/01-meeting-strategist/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Prepare a meeting](tasks/prepare-meeting.md) | "Prepare me for the 10:00 call with Example Co" | A1 |
| [Is this meeting needed](tasks/meeting-needed.md) | "Do I need this meeting?" | A0 |
| [Live decision and action log](tasks/live-log.md) | "Start logging this meeting" | A1 |
| [Finish and follow up](tasks/finish-and-follow-up.md) | "Wrap up the meeting and draft the follow-up" | A2 |
| [Open actions and promises](tasks/action-nudges.md) | "What is still open from my meetings?" | A2 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [People researcher](agents/people-researcher.md) | `hive-researcher` | Finds public facts about the company and the people who will attend. |
| [History finder](agents/history-finder.md) | `hive-worker` | Finds past decisions and open actions linked to this meeting. |
| [Meeting strategist](agents/meeting-strategist.md) | `hive-planner` | Sets the goal, the fallback position and the points to avoid. |
| [Agenda writer](agents/agenda-writer.md) | `hive-writer` | Turns the goal into a timed agenda and a list of material to bring. |
| [Live logger](agents/live-logger.md) | `hive-worker` | Turns typed or pasted notes into decisions, actions and open questions. |
| [Follow-up writer](agents/follow-up-writer.md) | `hive-writer` | Drafts the summary mail and the reminder list from confirmed items. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G1`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/w1/`

## Needed from you

- Employer permission: set employer_allows_claude in config/profile.local.yaml
- Calendar login, if you want meetings to be read automatically
- A decision on recording and consent before any transcription tool is added
