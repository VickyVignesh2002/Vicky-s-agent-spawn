---
id: p3
name: Email assistant
skill: hive-email
description: Use when the user asks to sort, summarize, search, answer, clean or follow up on email, find junk or phishing, unsubscribe, or make a reply template.
privacy: private
gate: G1
---

# P3. Email assistant

Reads new mail, sorts it and tells you what needs an answer. It writes drafts in your tone and reminds you about open threads. Nothing is sent, deleted or unsubscribed until you approve it.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/03-email-assistant/README.md), [technical](../../../.docs/10-personal/03-email-assistant/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Sort and label the inbox](tasks/inbox-sort.md) | "Sort my new mail" | A1 |
| [Summaries and daily brief](tasks/daily-mail-brief.md) | "What needs my answer today?" | A1 |
| [Draft a reply](tasks/write-reply.md) | "Answer the recruiter and accept Tuesday" | A2 |
| [Follow-up nudges](tasks/follow-ups.md) | "Who has not replied to me?" | A2 |
| [Bulk clean-up and unsubscribe](tasks/clean-and-unsubscribe.md) | "Clean my newsletters" | A2 |
| [Junk and security review](tasks/security-review.md) | "Is this mail a scam?" | A1 |
| [Smart templates](tasks/make-template.md) | "Save this reply as a template called Interview yes" | A1 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Mail fetcher](agents/mail-fetcher.md) | `hive-mail-reader` | Reads the needed threads and returns short structured facts. |
| [Security filter](agents/security-filter.md) | `hive-mail-reader` | Finds junk, phishing and risky senders, and explains why. |
| [Sorter](agents/sorter.md) | `hive-worker` | Chooses a label and an urgency for each thread. |
| [Thread summarizer](agents/thread-summarizer.md) | `hive-mail-reader` | Shortens one long thread and lists its open questions. |
| [Draft writer](agents/draft-writer.md) | `hive-writer` | Writes a reply from the summary, a template and your style. |
| [Follow-up tracker](agents/follow-up-tracker.md) | `hive-worker` | Finds unanswered mail and promises that are due. |
| [Newsletter cleaner](agents/newsletter-cleaner.md) | `hive-mail-reader` | Groups newsletters by sender and prepares an unsubscribe list. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G1`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p3/`

## Needed from you

- Your VIP list and tone, optional but useful
- Employer permission before a work mailbox is used
