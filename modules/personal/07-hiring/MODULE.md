---
id: p7
name: Hiring
skill: hive-jobs
description: Use when the user wants job openings, hiring signals, a job fit score, resume or cover note, application tracking, offer comparison or a 90-day plan.
privacy: private
gate: G3
---

# P7. Hiring

Finds openings that fit your terms and explains each score. It prepares truthful application packs and helps with interviews, offers and the first 90 days. You approve every application.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/07-hiring/README.md), [technical](../../../.docs/10-personal/07-hiring/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Build my fact list](tasks/build-profile.md) | "Update my job profile from my website" | A1 |
| [Find matching jobs](tasks/find-jobs.md) | "Find jobs that fit me" | A1 |
| [Find jobs posted today](tasks/daily-new-jobs.md) | "Show me today's new jobs" | A1 |
| [Hiring signal analysis](tasks/hiring-signals.md) | "Which AI companies in the Gulf may hire soon?" | A1 |
| [Prepare an application](tasks/application-pack.md) | "Prepare my application for this job" | A2 |
| [Track and follow up](tasks/track-and-follow-up.md) | "What is happening with my applications?" | A2 |
| [Interview preparation](tasks/interview-prep.md) | "Prepare me for the interview on Tuesday" | A1 |
| [Compare offers and plan joining](tasks/compare-offers.md) | "Compare these two offers and plan my first 90 days" | A1 |
| [Skill gaps](tasks/skill-gaps.md) | "Which skills am I missing for the jobs I like?" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Profile keeper](agents/profile-keeper.md) | `hive-worker` | Keeps one list of facts about you that every application must use. |
| [Job collector](agents/job-collector.md) | `hive-researcher` | Collects open jobs from allowed public sources and removes duplicates. |
| [Hiring signal analyst](agents/signal-analyst.md) | `hive-researcher` | Finds dated signs that a company is hiring or will hire soon. |
| [Fit scorer](agents/fit-scorer.md) | `hive-worker` | Applies your must-have rules and visible weights to each job. |
| [Company and scam checker](agents/company-checker.md) | `hive-researcher` | Checks if an employer is real, stable and well known. |
| [Resume and application writer](agents/application-writer.md) | `hive-writer` | Builds a truthful resume version, cover note and form answers for one job. |
| [Offer and onboarding analyst](agents/offer-analyst.md) | `hive-worker` | Compares offers and builds the plan for joining and the first 90 days. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G3`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p7/`

## Needed from you

- Target job titles, countries and minimum pay
- Your confirmation of each fact, including the 3 years wording
- Company board names to follow, one on each line in `workspace/p7/boards.txt`
