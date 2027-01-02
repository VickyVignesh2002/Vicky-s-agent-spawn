---
id: p8
name: Survey and interview
skill: hive-interview
description: Use when the user wants a survey, discussion guide, transcript coding, theme clustering, a simulated concept test or a mock interview.
privacy: private
gate: G2
---

# P8. Survey and interview

Designs interviews and surveys, finds themes in real answers, and helps you practise. Simulated people are used only to test your questions. They are never counted as evidence.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/08-survey-interview/README.md), [technical](../../../.docs/10-personal/08-survey-interview/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Write a discussion guide](tasks/design-guide.md) | "Prepare an interview guide to learn how factories handle safety alerts" | A1 |
| [Write a survey](tasks/design-survey.md) | "Draft a ten question survey about meeting notes" | A2 |
| [Rehearse with simulated people](tasks/rehearse-study.md) | "Test this guide on five simulated users" | A1 |
| [Early concept test](tasks/concept-test.md) | "Find weak points in this idea before I show it to customers" | A1 |
| [Code and cluster transcripts](tasks/analyse-transcripts.md) | "Find the themes in these interviews" | A1 |
| [Mock interview](tasks/mock-interview.md) | "Give me a mock interview for this job" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Research planner](agents/research-planner.md) | `hive-planner` | Turns your goal into research questions, a method and a sample. |
| [Guide and survey writer](agents/guide-writer.md) | `hive-writer` | Writes discussion guides, questionnaires and consent text. |
| [Question checker](agents/question-checker.md) | `hive-reader` | Finds leading, double, unclear or loaded questions. |
| [Simulated respondent](agents/simulated-respondent.md) | `hive-writer` | Plays an invented person to test if the guide works. |
| [Transcript and privacy cleaner](agents/transcript-cleaner.md) | `hive-worker` | Checks consent, prepares transcripts and replaces personal details with code. |
| [Transcript coder](agents/coder.md) | `hive-reader` | Labels parts of real transcripts with a shared codebook. Runs twice, as coder A and coder B. |
| [Theme builder](agents/theme-builder.md) | `hive-worker` | Groups labels into themes and counts unique real people. |
| [Mock interviewer and coach](agents/interview-coach.md) | `hive-writer` | Asks realistic interview questions and gives fair feedback on your answers. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G2`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p8/`

## Needed from you

- Consent from each person before their interview is analysed
- faster-whisper and Kokoro, only for voice practice and audio files
