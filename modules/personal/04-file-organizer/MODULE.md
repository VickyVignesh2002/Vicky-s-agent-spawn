---
id: p4
name: File organizer
skill: hive-files
description: Use when the user wants to clean Downloads, rename, sort or find files, remove duplicates, free disk space, check a risky file, start a project folder, or use Telegram storage.
privacy: private
gate: G0
---

# P4. File organizer

Tidies your folders by what the files contain. It shows a plan first, and every move can be undone. It also finds duplicates, risky files and wasted space, and prepares files for cold storage.

Run tasks with [agents/RUN.md](../../../agents/RUN.md). Design notes: [simple](../../../.docs/10-personal/04-file-organizer/README.md), [technical](../../../.docs/10-personal/04-file-organizer/architecture.md).

## Tasks

| Task | Say something like | Highest action level |
|---|---|---|
| [Clean Downloads and sort by content](tasks/clean-downloads.md) | "Clean my Downloads folder" | A1 |
| [Undo a file plan](tasks/undo-last.md) | "Undo the last clean-up" | A1 |
| [Find duplicates](tasks/find-duplicates.md) | "Find duplicate files in Documents" | A1 |
| [Save disk space](tasks/free-space.md) | "My C drive is full, help" | A3 |
| [Check for malicious files](tasks/risky-file-check.md) | "Is this file safe?" | A1 |
| [Archive old files to D](tasks/archive-cold-files.md) | "Move old files to cold storage" | A1 |
| [Prepare files for Telegram storage](tasks/telegram-storage.md) | "Prepare these files for Telegram Drive" | A1 |
| [Telegram Desktop space settings](tasks/telegram-desktop-space.md) | "Move the Telegram cache to another drive" | A0 |
| [Create a project folder](tasks/new-project.md) | "Start a new Python project called demo" | A1 |
| [Check cloud storage](tasks/cloud-space.md) | "How full are my OneDrive and Google Drive?" | A0 |

## Team

| Role | Worker type | Job |
|---|---|---|
| [Scanner](agents/scanner.md) | `hive-worker` | Lists files with size, date, type and hash, and sorts out the unsafe ones. |
| [Content reader](agents/content-reader.md) | `hive-reader` | Reads a document and returns its topic, date and kind. |
| [Image sorter](agents/image-sorter.md) | `hive-worker` | Groups images with a local vision model. |
| [Plan builder and namer](agents/plan-builder.md) | `hive-worker` | Turns rules and file facts into a plan of moves and names. |
| [Duplicate finder](agents/duplicate-finder.md) | `hive-worker` | Finds exact copies, similar images and near copies of documents. |
| [Space and storage expert](agents/space-expert.md) | `hive-worker` | Shows what fills each drive and what is safe to remove or move. |
| [Cold storage and cloud keeper](agents/storage-keeper.md) | `hive-worker` | Prepares archives for D and for Telegram Drive, and checks cloud space. |
| [Project scaffolder](agents/scaffolder.md) | `hive-worker` | Creates a clean starter folder for a new project. |

The gate (`hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`) checks results. Default level: `G0`.

## Settings and tools

- Settings: [config.yaml](config.yaml)
- Tools and their status: [tools/tools.md](tools/tools.md)
- Output: `workspace/p4/`

## Needed from you

- Which folders it may work on. Downloads only until you say more.
- Telegram Drive installed and signed in by you, for Telegram storage
- rclone for OneDrive and Google Drive checks
