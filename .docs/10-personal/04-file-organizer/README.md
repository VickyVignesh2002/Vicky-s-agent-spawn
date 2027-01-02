# P4. Intelligent file organizer

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/04-file-organizer](../../../modules/personal/04-file-organizer/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

## In simple terms

This module tidies your Downloads and other folders. It reads what a file is about, gives it a clear name, and moves it to the right place. It finds duplicates, risky files and wasted space. You always see the plan first, and every move can be undone.

## What it covers

| Part | What it does |
|---|---|
| Inbox and Downloads cleanup | Sorts old and new files into clear folders |
| Content-based filtering and categorization | Uses the text inside, not only the file name |
| Watch folders | Handles new files soon after they arrive |
| Rules and AI together | Your rules decide first. AI helps only when no rule fits. |
| Descriptive renaming | `scan0042.pdf` becomes `2026-12-04_electricity-bill.pdf` |
| Tagging and indexing | You can find a file by topic, date or person |
| Visual image sorting | Groups screenshots, receipts, photos and documents |
| Malicious file finder | Checks file type, signature and behaviour signs, then quarantines |
| Project scaffolding | Creates a clean starter folder for a new project |
| Storage saver | Shows what fills each drive and what is safe to remove |
| Duplicate packages | Finds repeated `node_modules`, pip, uv, npm and Docker data |
| Hash deduplication | Finds exact copies |
| Semantic deduplication | Finds near copies, such as `report_final` and `report_final2` |
| Archive and cold storage | Moves old, unused files to drive D |
| Cloud storage monitoring | Space and large files in OneDrive, Google Drive and Telegram |
| Undo history (added by me) | Every batch can be reversed |
| Old installer finder (added by me) | Lists setup files for programs already installed |

## How it helps you

Example: your C drive has 59 GB free. The module finds large package caches, 31 exact copies and some old installers. It shows a plan with the space each step would free. You approve two of the three steps, and the third is left alone.

- You find files by meaning.
- You win back space without fear of losing something.
- New downloads do not pile up.
- Suspicious files are caught before you open them.

## What you will see

The numbers are examples.

```text
+------------------------------------------------------------------+
| FILES        C 59 GB free    D 1286 GB free    V 64 GB free      |
+------------------------------------------------------------------+
| PLAN 18      42 files from Downloads          [Preview] [Apply]  |
|   scan0042.pdf      ->  Finance/2026-12-04_electricity-bill.pdf  |
|   IMG_8831.png      ->  Images/Receipts/2026-12-01_cafe.png      |
|   setup(3).exe      ->  Quarantine   reason: type mismatch       |
+------------------------------------------------------------------+
| SAVE SPACE                                                       |
|   Package caches         6.2 GB     safe, can be downloaded again|
|   Exact copies, 31       2.4 GB     [Compare]                    |
|   Not opened for a year  9.8 GB     move to D                    |
+------------------------------------------------------------------+
| HISTORY   Plan 17 applied yesterday           [Undo]             |
+------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| `hive-files` MCP server | Scan, plan, apply and undo | Not built |
| Local text and image models | Understand content offline | `qwen3-vl:2b` is installed |
| Windows Defender | First malware check | Part of Windows |
| Magika, ClamAV, YARA-X | Extra checks | Not installed |
| Czkawka | Duplicates and similar images | Not installed |
| rclone | OneDrive and Google Drive | Not installed |
| Space on D | Archive and quarantine | 1286 GB free |

## How to configure it

```yaml
# config/modules/p4.yaml
enabled: true
engine: local                  # file content stays on this laptop
privacy: private
gate: G0                       # G1 for AI-made names and groups
mode: preview                  # preview or auto_safe
watch:
  - { path: "~/Downloads", wait_minutes: 10 }
never_touch: ["C:/Windows", "C:/Program Files", "**/.git/**"]
naming: "{date}_{topic}"
max_files_per_plan: 200
quarantine: { path: "D:/HiveData/quarantine", keep_days: 30 }
archive:
  path: "D:/Archive"
  after_days_unused: 365
duplicates: { exact: suggest, similar_images: suggest, similar_text: suggest }
cloud: { onedrive: false, google_drive: false, telegram: false }
```

| You want | Change |
|---|---|
| Automatic filing of safe types | `mode: auto_safe`. Undo still works. |
| Another folder watched | Add it to `watch` |
| A fixed rule | Say "invoices always go to Finance/Invoices" |
| A different name style | Edit `naming` |
| A protected folder | Add it to `never_touch` |

## What it will not do

- It will not delete for ever. Files go to quarantine or the Recycle Bin, and you empty them.
- It will not touch Windows, program folders or Git internals.
- It is not a full antivirus. It adds checks to Windows Defender and does not replace it.
- It will not identify people in photos.
- For Telegram it uses only file names, sizes and dates in plain code. Telegram's terms limit AI use of its data. See [security](../../00-foundation/10-security-privacy-approvals.md).

## Questions for you

| Question | Default |
|---|---|
| Which folders may it work on? | Downloads only |
| Is there a folder style you like? | By area: Work, Finance, Study, Projects, Images |
| Are C, D, J and V separate physical disks? | Treated as possibly the same disk, so D is not called a backup |
| How do you store files in Telegram? | Monitoring stays off until you explain |
