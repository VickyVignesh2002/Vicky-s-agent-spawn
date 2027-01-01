# W1. Meeting Strategist: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/01-meeting-strategist](../../../modules/work/01-meeting-strategist/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the simple view: [README.md](README.md). Shared parts are described in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [quality gate](../../00-foundation/04-quality-gate.md) and [model pipeline](../../00-foundation/05-model-pipeline.md).

Team pattern: **pipeline** in three stages, with a small fan-out while preparing.

## Agent team

Tiers show the preferred engine. Until your employer allows Claude for work data, every T4 and T5 step runs on T2 instead and is labelled as fallback.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Planner | Reads the calendar entry, picks what to prepare | T1 | Calendar read, `hive-rag` | Change the calendar |
| People researcher | Collects roles, past contact and company news | T2 | `hive-rag`, mcp-searxng | Open LinkedIn |
| History reader | Finds past decisions and open actions | T1 | `hive-rag`, SQLite read | Send anything |
| Strategist | Writes the goal, fallback position, likely questions | T5 | None | See raw web pages |
| Agenda writer | Makes a timed agenda with the needed decisions | T2 | None | Invite people |
| Listener | Turns speech into text on this laptop | Speech model | `local_transcribe` | Start without the consent flag |
| Live logger | Spots decisions, actions and questions in short windows of text | T1 | None | Mark an item as final |
| Finisher | Merges live items with the full transcript | T2, then T5 | `hive-rag` | Add items with no matching words |
| Follow-up writer | Drafts the mail and sets reminders | T2 or T5 | Mail draft | Send |
| Validator, verifier, citation checker, critic | Shared gate | T0 to T5 | `hive-gate` | Edit the draft |

## Flow

```mermaid
flowchart TB
    CAL["Calendar entry or your request"] --> PL["Planner"]
    PL --> PR["People researcher"]
    PL --> HI["History reader"]
    PR --> ST["Strategist"]
    HI --> ST
    ST --> AG["Agenda writer"]
    AG --> G1["Gate"]
    G1 --> BR["One-page brief"]
    BR --> CO{"Consent confirmed?"}
    CO -->|"no"| TY["Typed notes only"]
    CO -->|"yes"| LI["Listener"]
    LI --> LL["Live logger"]
    TY --> LL
    LL --> SC["Live list on your screen"]
    SC --> FI["Finisher"]
    FI --> G2["Gate"]
    G2 --> ME["Meeting record"]
    ME --> FU["Follow-up draft"]
    ME --> AC["Actions and reminders"]
    ME --> DE["Decisions offered to W3"]
    FU --> AP["Your approval"]
```

## Sequence

```mermaid
sequenceDiagram
    actor You
    participant Core as hive-core
    participant Team as Meeting team
    participant RAG as hive-rag
    participant STT as Local speech to text
    participant Gate as Quality gate
    participant W3 as Decision Journal
    participant Mail as Mail tool

    Core->>Team: 30 minutes before, prepare the brief
    Team->>RAG: Past notes, open actions, people
    RAG-->>Team: Passages with source IDs
    Team->>Gate: Brief and agenda
    Gate-->>You: Checked brief
    You->>Core: Start, consent confirmed
    loop About every 20 seconds
        STT->>Team: New text with time marks
        Team-->>You: Possible decisions and actions
        You->>Team: Fix or confirm with one click
    end
    You->>Core: Stop
    Team->>Team: Build the final record from the full transcript
    Team->>Gate: Record with time marks as sources
    Gate-->>You: Record and follow-up draft
    You->>Core: Approve the mail
    Core->>Mail: Send the approved version only
    You->>W3: Accept decisions for the journal
```

## Model pipeline

```mermaid
flowchart LR
    AU["Audio"] --> VAD["Code: remove silence"]
    VAD --> WH["faster-whisper small, local"]
    WH --> WI["Code: split into short windows"]
    WI --> T1["T1 live logger"]
    T1 --> UI["Live list"]
    WH --> FT["Full transcript"]
    FT --> T2["T2 per-topic summary"]
    T2 --> AL{"Claude allowed for work data?"}
    AL -->|"yes"| T5["T5 final summary and mail"]
    AL -->|"no"| T2B["T2 final summary, labelled"]
    T5 --> G["Gate"]
    T2B --> G
```

| Step | First choice | Fallback |
|---|---|---|
| Brief | T5, or T2 while work data is local only | T2, then a template filled by code |
| Speech to text | faster-whisper on the GPU | whisper.cpp on the CPU, after the meeting |
| Live logging | T1 | Keyword rules such as "we agreed" and "by Friday" |
| Final summary | T5 or T2 | T2, or wait in the queue |
| Follow-up mail | T5 or T2 | Template with the action table |

Only one local model fits in GPU memory at a time. Speech to text gets the GPU during a meeting, and the live logger runs on the CPU. Speed needs a test on this laptop. If it is too slow, actions appear after the meeting instead of live.

## RAG

```mermaid
flowchart LR
    BR["Briefs and agendas"] --> SC["Scan and tag"]
    TR["Checked transcripts"] --> SC
    AC["Actions and decisions"] --> TB[("SQLite tables")]
    SC --> CH["Split by topic and speaker turn"]
    CH --> EM["bge-m3 on CPU"]
    EM --> W1[("Collection w1")]
    W1 --> RD["Readers: W1, W3, W5"]
    W2[("w2 leads")] --> Q["W1 questions"]
    W3[("w3 decisions")] --> Q
    W5[("w5 products")] --> Q
    EN[("shared/entities")] --> Q
    P3["P3 facts only"] --> Q
    W1 --> Q
```

| Item | Value |
|---|---|
| Collection | `w1`, privacy class `work` |
| Goes in | Briefs, agendas, checked transcripts, final summaries |
| Stays out | Raw audio, unchecked live notes |
| Metadata | `meeting_id`, `date`, `people`, `company_id`, `topic`, `speaker`, `time_mark`, `consent` |
| Read by | W1, W3, W5 |
| Expiry | Transcripts 180 days, summaries kept until you delete them |

## Data tables

| Table | Main fields |
|---|---|
| `meetings` | `id`, `title`, `start`, `app`, `goal`, `consent_status`, `consent_time`, `audio_deleted_at` |
| `meeting_people` | `meeting_id`, `entity_id`, `role`, `attended` |
| `transcript_segments` | `id`, `meeting_id`, `start_s`, `end_s`, `speaker`, `text`, `confidence` |
| `actions` | `id`, `meeting_id`, `task`, `owner`, `due`, `status`, `segment_id`, `direction` (mine or theirs) |
| `meeting_decisions` | `id`, `meeting_id`, `decision`, `agreed_by`, `segment_id`, `sent_to_w3` |

## Checks

Default level is G1. Client meetings use G2. At G1, code checks that time marks and quoted words exist, and the local critic runs. The full verifier and citation checker run at G2.

| Checker | What it checks here |
|---|---|
| Validator | Agenda times add up. Every action has an owner and a date, or is marked as missing. Nobody is listed who was not invited or present. |
| Verifier | Each decision and action matches words in the transcript at the given time mark |
| Citation checker | Every time mark exists. News in the brief has a working link and a date. |
| Critic | Was this really a decision, or only an idea? Is an objection missing? Does the mail promise more than was said? |

If a speaker says "maybe" or "let me check", the item is saved as an open question, not as a decision.

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP | Google Calendar connector, or google_workspace_mcp | Planner | Meeting details |
| MCP | ms-365-mcp-server | Planner, follow-up writer | Outlook calendar, if you use it |
| MCP | mcp-searxng | People researcher | Public company news |
| MCP, custom | `hive-rag` | Most agents | Past meetings and decisions |
| MCP, custom | `hive-local` | Listener, live logger | `local_transcribe`, `local_run` |
| MCP, custom | `hive-gate` | Gate | Shared checks |
| Skill | `kwp: sales/call-prep` | Strategist | Call preparation structure |
| Skill | `kwp: sales/call-summary` | Finisher | Summary structure |
| Skill | `kwp: legal/meeting-briefing` | Strategist | Briefing structure for formal meetings |
| Skill | `ali: meetings` | Agenda writer | Agenda and notes patterns |
| Skill, custom | `hive-meeting` | All | Connects the three stages |
| Tool | faster-whisper, or Meetily | Listener | Local transcript |
| Custom code | `consent_gate` | Listener | Blocks recording until consent is saved |
| Custom code | `action_tracker` | Follow-up writer | Reminders and overdue list |

Meetily and faster-whisper do similar work. The plan is to test faster-whisper inside Hive first, and to use Meetily as a ready-made recorder if capturing meeting audio proves difficult.

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Read the calendar, prepare a brief | A0 | Not needed |
| Save notes, actions and reminders | A1 | Delete or edit |
| Start recording | Needs your consent click every time | Stop and delete |
| Send the follow-up mail | A2 | None after sending |
| Invite people or change a meeting | A2 | Change it back |
| Delete a transcript forever | A3 | None |

## When things fail

| Problem | What happens |
|---|---|
| Consent is not confirmed | Recording stays off. Typed notes still work. |
| Speech to text is too slow | Live view pauses, and the record is made afterwards |
| Laptop restarts during the meeting | Saved segments are kept, and the gap is marked |
| Calendar is not connected | You paste the title, people and goal |
| Claude limit is reached | T2 writes the summary with a fallback label |
| A name is unclear | Shown as "unclear name" with the time mark |

## Tests before it goes live

1. Recording cannot start without the consent record.
2. In a sample meeting with 10 known actions, at least 8 are found and none are invented.
3. Every decision links to the correct time in the transcript.
4. A "maybe" is never logged as a decision.
5. Audio is deleted on schedule, and a check confirms it is gone.
6. No work text leaves the laptop while `engine` is `local`.
7. The mail that is sent is identical to the version you approved.
8. Names and terms in a mixed English and Tamil sample are readable enough for you to correct quickly.
