# P4. Intelligent file organizer: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/04-file-organizer](../../../modules/personal/04-file-organizer/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Simple version: [README.md](README.md). Shared parts: [security](../../00-foundation/10-security-privacy-approvals.md), [model pipeline](../../00-foundation/05-model-pipeline.md).

The core idea is **plan, preview, apply, undo**. Models can only suggest entries in a plan. One small piece of tested code is allowed to touch files.

## Agent team

Pattern: pipeline.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Scanner | Lists files, sizes, dates and hashes | T0 | `scan` | Change files |
| Safety checker | File type, signature, malware signs | T0 | Magika, Defender, ClamAV, YARA-X | Run a file |
| Rule router | Applies your rules | T0 | Rule table | Guess |
| Content reader | Topic, date and type from text | T1 | Docling, `local_run` | Move files |
| Image sorter | Screenshot, receipt, document or photo | T1 vision | `local_vision` | Identify people |
| Namer | Suggests a clear name | T1 | None | Overwrite a name |
| Duplicate finder | Exact, similar image, similar text | T0, embeddings | Czkawka, `local_embed` | Delete |
| Space expert | Caches, old files, large folders | T0 | Disk tools | Clear a cache without approval |
| Cloud monitor | Space and large files in cloud storage | T0 | rclone, plain Telegram listing | Read Telegram content with AI |
| Scaffolder | Creates starter folders from templates | T0 | Templates | Overwrite a folder |
| Plan executor | Applies an approved plan and can undo it | T0 | `apply_plan`, `undo` | Act outside the plan |

## Flow

```mermaid
flowchart TB
    W["Watch folder or manual scan"] --> SC["Scanner"]
    SC --> ST{"File finished and not in use?"}
    ST -->|"no"| WT["Wait and try later"]
    ST -->|"yes"| SA{"Safety checker"}
    SA -->|"risky"| QP["Plan entry: quarantine"]
    SA -->|"clean"| RR{"Rule matches?"}
    RR -->|"yes"| PL["Plan builder"]
    RR -->|"no"| CT{"Kind of file"}
    CT -->|"text"| CR["Content reader"]
    CT -->|"image"| IS["Image sorter"]
    CR --> NA["Namer"]
    IS --> NA
    NA --> PL
    DF["Duplicate finder"] --> PL
    SE["Space expert"] --> PL
    QP --> PL
    PL --> VA{"Validator"}
    VA -->|"problem"| PL
    VA -->|"passed"| PR["Preview for you"]
    PR --> EX["Plan executor"]
    EX --> UN[("Undo journal")]
    EX --> IX[("File index")]
```

## Sequence

One Downloads cleanup with undo.

```mermaid
sequenceDiagram
    participant WF as Watcher
    participant SC as Scanner
    participant SF as Safety checker
    participant AI as Local models
    participant PB as Plan builder
    actor You
    participant EX as Plan executor
    participant FS as Disk

    WF->>SC: New files found
    SC->>FS: Read size, date and hash
    SC->>SF: Candidate files
    SF-->>PB: Risky files go to quarantine
    SF->>AI: Clean files that no rule covers
    AI-->>PB: Topic, name and confidence
    PB->>PB: Check clashes, path length and free space
    PB-->>You: Preview of every move
    You->>PB: Untick two files, approve the rest
    PB->>EX: Approved plan
    EX->>FS: Check hash again, then move
    EX->>EX: Write the undo journal before each step
    EX-->>You: Done, with an Undo button
    opt You change your mind
        You->>EX: Undo
        EX->>FS: Move back in reverse order
    end
```

## Duplicates: three steps, cheapest first

```mermaid
flowchart LR
    A["Same size"] --> B["Same hash: exact copy"]
    B -->|"images left"| C["Perceptual hash: same picture, other size"]
    B -->|"text left"| D["Embeddings: nearly the same text"]
    C --> E["Side by side for you"]
    D --> E
```

| Step | Suggests | Automatic? |
|---|---|---|
| Exact hash | Keep the copy with the best path and name | Suggested, you approve |
| Similar images | Keep the highest quality | Never automatic |
| Similar text | Shows differences and the newer date | Never automatic |

Two files with similar meaning can both matter, such as two signed versions of a contract. So similar files are only shown.

## Storage saver

| Target | How it is found | Safe step | Cost of the step |
|---|---|---|---|
| npm, pip and uv caches | Official cache commands | Clear through the tool itself | Next install downloads again |
| `node_modules` | Folder next to `package.json` and a lock file, project unused | Remove after approval | Run install again |
| Python `.venv` | Folder next to a lock or requirements file | Remove after approval | Create it again |
| Docker | `docker system df` | Unused images and build cache only. **Volumes are never included.** | Images download again |
| Ollama models | Last use and size | List only | Download again |
| Old installers | Version already installed | Recycle Bin | Download again |
| Unused large files | Last change and size | Move to D | Slower to reach |

Windows does not always record the last time a file was opened. The module therefore uses the change date as well, and never acts on age alone.

## Cloud monitoring

| Service | Method | AI use |
|---|---|---|
| OneDrive, Google Drive | rclone: space, listing, hashes where the service gives them | Only on files you choose |
| Telegram | Plain code that lists name, size and date | None |
| Telegram Desktop download folder | Ordinary local files | Off until you decide |

"Online-only" OneDrive files are skipped. Reading them would download them and fill the disk.

## Model pipeline

```mermaid
flowchart LR
    F["File"] --> R{"Rule?"}
    R -->|"yes"| P["Plan"]
    R -->|"no"| K{"Type"}
    K -->|"text"| T["First pages to T1"]
    K -->|"image"| V["qwen3-vl 2b"]
    T --> C{"Confident?"}
    V --> C
    C -->|"yes"| P
    C -->|"no"| B["Review folder, ask you"]
    B --> L["Your answer can become a rule"]
```

| Step | Preferred | Fallback |
|---|---|---|
| Scan, hash, rules, plan, undo | T0 | None needed |
| Topic and name | T1 | Keep the old name, move to Review |
| Images | T1 vision | Sort by type and date |
| Hard cases | Ask you | T4, only if you allow it for that folder |

## RAG

Collection `p4`. It holds a short description of each file, not a second copy.

```mermaid
flowchart LR
    F["Indexed file"] --> D["Short description and tags"]
    D --> E["bge-m3"]
    E --> P4[("Collection p4")]
    Q["Find my insurance letter from last year"] --> P4
    P4 --> O["Path, preview and date"]
    F --> S[("SQLite: path, hash, size")]
    S --> O
```

| Item | Value |
|---|---|
| Content | Description, tags, first lines |
| Metadata | `file_id`, `path`, `hash`, `type`, `date`, `tags`, `privacy` |
| Readers | P4 only |
| Expiry | Removed when the file is gone for 30 days |

Files with signs of passwords or ID numbers are indexed by name only.

## Data tables

| Table | Main fields |
|---|---|
| `files` | `id`, `path`, `size`, `hash`, `type`, `modified`, `tags`, `state` |
| `rules` | `id`, `condition`, `target`, `priority`, `made_by`, `times_used` |
| `plans` | `id`, `created`, `state`, `files_count`, `bytes_freed` |
| `plan_steps` | `plan_id`, `step`, `action`, `from`, `to`, `hash`, `reason`, `state` |
| `quarantine` | `file_id`, `original_path`, `reason`, `until` |
| `cloud_usage` | `service`, `date`, `used`, `total`, `largest_files` |

## Checks

Default level: G0. AI-made names and groups use G1.

| Checker | What it checks here |
|---|---|
| Validator | No overwrite, no protected path, legal Windows name, enough free space, hash unchanged since the scan |
| Verifier | The date and topic in the new name exist in the file |
| Citation checker | The reason points to the rule or the passage used |
| Critic | Does this break a project or shortcut? Is the file part of a set that should stay together? |

Folders that contain a project, such as one with `.git` or `package.json`, move as one unit or not at all.

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Custom MCP | `hive-files` | All agents here | `scan`, `plan_moves`, `apply_plan`, `undo` |
| Custom MCP | `hive-local` | Reader, sorter, duplicates | Text, vision, embeddings |
| Custom MCP | `hive-rag` | Search | Find files by meaning |
| MCP | Google Drive connector, `google_workspace_mcp`, `ms-365-mcp-server` | Interactive use | Cloud files. Each needs your sign-in. |
| Skill | `ant: pdf`, `ant: docx` | Content reader | Document reading |
| Skill | `sci: markitdown` | Content reader | Convert to text |
| Custom skill | `hive-files` | All agents here | Commands and folder rules |
| Tool | Magika, Defender, ClamAV, YARA-X | Safety checker | Risk checks |
| Tool | Czkawka | Duplicate finder | Copies and similar images |
| Tool | organize | Rule router | Rule ideas |
| Tool | rclone | Cloud monitor | OneDrive and Google Drive |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Scan and index | A0 | Not needed |
| Rename or move | A1, preview by default | Yes, from the journal |
| Quarantine | A1 | Restore button |
| Archive to D | A1 | Yes |
| Clear a cache, `node_modules` or unused Docker image | A3, because files are removed | Download or install again |
| Empty quarantine | A3 | None |
| Delete a cloud file | Not available | You do this yourself |

## When things fail

| Problem | What happens |
|---|---|
| File is open or still downloading | It is skipped and tried later |
| Power is lost during a move | The journal finishes or reverses the step at next start |
| Move between drives | Copy, compare hashes, then put the original in the Recycle Bin |
| Target name exists | A number is added, nothing is replaced |
| Disk is nearly full | The plan stops before the first move |
| A safe file was quarantined | You restore it, and the case is saved as a test |

## Tests before it goes live

1. A plan with 500 files is applied and fully undone, with equal hashes.
2. Power loss in the middle of a plan leaves no lost file.
3. Protected folders cannot be changed, even if a model suggests it.
4. The standard EICAR antivirus test file is quarantined.
5. A program renamed to `.pdf` is detected.
6. A Git project is never split.
7. Docker volumes never appear in a cleanup plan.
8. Everything works with the internet switched off, except cloud checks.
