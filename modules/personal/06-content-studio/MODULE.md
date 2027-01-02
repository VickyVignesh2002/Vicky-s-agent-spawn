---
id: p6
name: Content studio
skill: hive-content
description: Use when the user wants topic ideas, trends, a blog, post, script, newsletter, video analysis, SEO check, repurposing or comment replies.
privacy: private
gate: G2
---

# P6. Content studio

Turns an idea into checked content for each channel. It researches, drafts in your style, edits, checks facts and prepares every version. Nothing is published until you approve that exact version.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/06-content-studio/README.md), [technical](../../../.docs/10-personal/06-content-studio/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Weekly topics and trends](tasks/weekly-topics.md) | "Find five topics I could write about this week" | A1 |
| [Write an article or post](tasks/write-piece.md) | "Write a blog post about running agents on a 4 GB laptop" | A1 |
| [Script or talk outline](tasks/write-script.md) | "Make a 90 second video script from this post" | A1 |
| [Analyse a video](tasks/analyse-video.md) | "Study this video file and tell me why it works" | A1 |
| [Repurpose for each channel](tasks/repurpose.md) | "Turn this article into a short post, newsletter and slides" | A1 |
| [SEO and CMS check](tasks/seo-cms-check.md) | "Check this page before I update my website" | A2 |
| [Publish an approved version](tasks/publish.md) | "Publish the newsletter version" | A2 |
| [Sort comments and feedback](tasks/triage-comments.md) | "Sort these comments and draft replies" | A2 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Editor in chief](agents/editor-in-chief.md) | `hive-planner` | Turns a request into a clear brief with audience, one main message, channels and limits. |
| [Trend scout](agents/trend-scout.md) | `hive-researcher` | Finds rising topics in your field and shows the evidence for each. |
| [Content researcher](agents/content-researcher.md) | `hive-researcher` | Collects the facts and sources a piece needs. |
| [Video analyst](agents/video-analyst.md) | `hive-worker` | Transcribes a video you may use and studies its hook, structure and pace. |
| [Outline and script writer](agents/outliner.md) | `hive-writer` | Creates outlines for articles and scripts for videos and talks. |
| [Draft writer and editor](agents/draft-writer.md) | `hive-writer` | Writes and edits the main draft in your voice. |
| [Repurposer](agents/repurposer.md) | `hive-writer` | Turns one approved main draft into a version for each channel. |
| [SEO and community editor](agents/seo-and-comments.md) | `hive-writer` | Checks search and CMS details, and groups comments into useful replies. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p6/`

## Needed from you

- Your topics, channels and two or three writing samples
- A list of client and project names to block
- Access to the website repository, for CMS drafts
