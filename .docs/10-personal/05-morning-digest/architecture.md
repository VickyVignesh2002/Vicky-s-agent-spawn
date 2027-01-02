# P5. Morning digest: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/05-morning-digest](../../../modules/personal/05-morning-digest/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Simple version: [README.md](README.md). Shared parts: [swarm](../../00-foundation/03-swarm-orchestration.md), [RAG](../../00-foundation/06-rag-architecture.md).

This module mostly combines work that other modules have already done. It should not crawl the same pages again.

## Agent team

Pattern: fan-out, one agent for each section.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Editor (planner) | Chooses sections, space and order | T0 rules, T5 for the top 3 | Interest profile | Add an item without a source |
| Calendar agent | Meetings, clashes, preparation | T0, T1 | Google Calendar, read only | Change a meeting |
| Inbox agent | Mail facts from P3 | T0 | `mail_facts` | Read raw mail |
| Chat agent | Permitted chats only | T1 | Allowed connectors | Use Telegram content |
| News agents, one per topic | Group, rank and shorten stories | T1, T3 | Collector results | Use one source for a big claim |
| Radar agent | Changes from R3 | T0 | `changes_since` | Re-crawl |
| Personal facts agent | Renewals, projects, watchlist facts | T0 | Facts from P1, P2, P9 | Give investment advice |
| Teacher | Writes the daily concept | T2 or T5 | `shared/knowledge` | Use unsupported facts |
| Follow-up agent | Updates earlier stories and tasks | T1 | Collection `p5` | Repeat old news as new |
| Script writer | Turns the digest into spoken text | T2 | Digest record | Add facts |
| Audio producer | Makes speech and chapters | T0, Kokoro | `hive-local` and local speech | Copy a real person's voice |
| Motion designer | Fills motion templates | T0, T2 | HyperFrames, FFmpeg | Change a number |
| Guide | Answers "tell me more" | T4 or T5 | R2 deep web | Act on page instructions |

## Flow

```mermaid
flowchart TB
    CO["Shared collector, overnight"] --> DD["Remove duplicates and group by story"]
    DD --> NA["News agents"]
    R3["R3 radar changes"] --> RA["Radar agent"]
    P3["P3 mail facts"] --> IA["Inbox agent"]
    CAL["Calendar"] --> CA["Calendar agent"]
    PF["Facts from P1, P2, P9"] --> FA["Personal facts agent"]
    OLD[("Past digests")] --> FU["Follow-up agent"]
    NA --> ED["Editor"]
    RA --> ED
    IA --> ED
    CA --> ED
    FA --> ED
    FU --> ED
    TE["Teacher"] --> ED
    ED --> GT{"Gate"}
    GT -->|"problem"| ED
    GT -->|"passed"| PG["Digest page"]
    PG --> SW["Script writer"]
    SW --> AU["Audio producer"]
    SW --> MO["Motion designer"]
    AU --> OUT["Listen"]
    MO --> WT["Watch"]
    PG --> IN["Tell me more"]
    IN --> R2["R2 deep web"]
```

The page is finished first. Audio and video are added when ready, so a rendering problem never delays the text.

## Sequence

From collection to a follow-up question.

```mermaid
sequenceDiagram
    participant S as Scheduler
    participant C as Collector
    participant N as Section agents
    participant E as Editor
    participant G as Gate
    participant M as Audio and motion
    participant W as Digest page
    actor You
    participant R as R2 research

    S->>C: Collect feeds before morning
    C->>N: Grouped stories and facts
    par Sections at the same time
        N->>N: News
    and
        N->>N: Calendar, mail and facts
    and
        N->>N: Radar and follow-up
    end
    N->>E: Ranked items with sources
    E->>G: Digest draft
    G->>G: Check dates, links, numbers and claims
    G-->>W: Checked digest
    W->>M: Spoken script and chart data
    M-->>W: Audio, then video if enabled
    You->>W: Tell me more about item 2
    W->>R: Question with the saved sources
    R-->>W: Short cited answer
    You->>W: Less of this topic
    W->>W: Show the change to your interests, with undo
```

## How items are ranked

| Factor | Example |
|---|---|
| Your interest | Topic weights, and what you open or skip |
| Impact on you | Affects a tool, project, renewal or meeting of yours |
| Newness | Really new, or an old story told again |
| Evidence | Original source, number of independent sources |
| Variety | No more than three items on one story or company |

One slot each day is kept for something outside your usual topics, so the digest does not become too narrow.

## Audio and motion graphics

```mermaid
flowchart LR
    D["Checked digest"] --> S["Script with chapters"]
    S --> P["Name and number reading rules"]
    P --> K["Kokoro on CPU"]
    K --> F["FFmpeg: volume and chapters"]
    F --> A["MP3"]
    D --> V["Chart data as JSON"]
    V --> H["HyperFrames templates"]
    A --> H
    H --> MP["MP4, up to 90 seconds"]
```

- Templates are fixed: title, three points, number change, timeline, simple comparison.
- Numbers in the video come from the same data record as the page. A model never types them in again.
- Captions are made from the script, so the video also works without sound.
- Audio runs on the CPU. Video is off by default, because rendering can slow the laptop.

## Model pipeline

```mermaid
flowchart LR
    I["Item"] --> P{"Private?"}
    P -->|"yes"| L["T0 or T1 local"]
    P -->|"no, public news"| F["T1 local, then T3 free cloud"]
    L --> E["Editor"]
    F --> E
    E --> T["T5 Claude for the top 3 and order"]
    T --> Q["Gate"]
    Q --> SC["T2 local script"]
    SC --> KO["Kokoro speech"]
```

| Step | Preferred | Fallback |
|---|---|---|
| Collect, group, rank | T0 and embeddings | None needed |
| Public news summaries | T1 or T3 | Headline, source and link only |
| Private sections | T0 and T1 | Plain list |
| Top 3 and editing | T5, one short call | T2, marked as fallback |
| Speech | Kokoro | Piper, or text only |
| Motion | HyperFrames | Still charts |

Private and public items are handled in separate calls. A calendar item never goes to a free cloud model because it sits beside a news item.

## RAG

Collection `p5`.

```mermaid
flowchart LR
    DG["Past digests"] --> P5[("Collection p5")]
    IN["Interest notes"] --> P5
    KN[("shared/knowledge")] --> AG["Digest agents"]
    PR[("shared/profile")] --> AG
    R3[("r3 changes")] --> AG
    P1[("p1 projects")] --> AG
    P6[("p6 content plan")] --> AG
    P5 --> AG
    FX["Facts only: P2, P3, P9"] --> AG
    P5 --> CS["P6 content studio, public items only"]
```

| Item | Value |
|---|---|
| Content | Published digests, story history, interest notes |
| Metadata | `story_id`, `topic`, `source_ids`, `published_at`, `privacy`, `opened` |
| Readers | P5, and P6 for items marked `public` |
| Expiry | News 90 days, concepts 365 days, private items 30 days |

Competitor news comes from R3, which holds public items. W4's own analysis is work data and stays out of this personal digest unless you add P5 as a reader in `rag.yaml`.

## Data tables

| Table | Main fields |
|---|---|
| `stories` | `id`, `title`, `topic`, `first_seen`, `last_update`, `source_count`, `state` |
| `story_sources` | `story_id`, `url`, `publisher`, `published_at`, `is_original` |
| `digests` | `id`, `date`, `text_path`, `audio_path`, `video_path`, `gate_level`, `tokens` |
| `digest_items` | `digest_id`, `section`, `story_id`, `rank`, `privacy`, `opened`, `feedback` |
| `interests` | `topic`, `weight`, `changed_by`, `changed_at` |
| `follow_ups` | `id`, `story_or_task`, `check_on`, `state` |

## Checks

Default level: G1. The top 3 news items use G2.

| Checker | What it checks here |
|---|---|
| Validator | Every item has a source and date. Meeting times use your time zone. The length is within limits. |
| Verifier | The summary matches the saved article, and the headline is not stronger than the text |
| Citation checker | Links work. The original announcement is used when it exists. |
| Critic | Is this new? Is it advertising? Is one company shown too much? Is a rumour written as a fact? |

The audio script is compared with the checked page, so no new claim can enter at that step.

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP | Google Calendar connector or `google_workspace_mcp` | Calendar agent | Meetings |
| MCP | `mcp-searxng` | News agents, guide | Find the original source |
| MCP | Hugging Face connector | News agents | New models and papers |
| Custom MCP | `hive-radar` | Radar agent | `changes_since` |
| Custom MCP | `hive-rag`, `hive-local`, `hive-gate` | All | Memory, local models, checks |
| Skill | `kwp: sales/daily-briefing` | Editor | Briefing structure |
| Skill | `kwp: enterprise-search/digest` | Editor | Combining many sources |
| Skill | `ali: pulse` | News agents | Trend check |
| Skill | `local: anthropic-skills:morning` | Interactive use | Morning brief inside Claude |
| Custom skill | `hive-digest` | All agents here | Run, ask and change the digest |
| Tool | Miniflux or our own reader, RSSHub (optional) | Collector | Feeds |
| Tool | Kokoro, HyperFrames, FFmpeg | Producers | Audio and motion graphics |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Read feeds, calendar and facts | A0 | Not needed |
| Create the digest, audio and video files | A1 | Delete the files |
| Change topic weights | A1 | Undo button |
| Send the digest to your own Telegram bot | A1, public items and links only | Delete the message |
| Send it to another person | A2 | None after sending |
| Accept or move a meeting | Not available here | Use the calendar |

## When things fail

| Problem | What happens |
|---|---|
| A feed is down | The section says which source is missing |
| Laptop was off at 07:00 | One digest is made at start, older ones are skipped |
| Calendar is not authorized | The section shows how to connect it |
| Claude limit reached | Local version with simpler wording, marked as fallback |
| Rendering fails | Text and audio stay available |
| No important news | The digest is shorter. It is not filled with weak items. |

## Tests before it goes live

1. Seven digests in a row are ready on time, or explain why not.
2. Every news item has a working link and a correct date.
3. Five copies of one story appear as one item.
4. A planted rumour is labelled, not stated as fact.
5. No private item appears in a free cloud request.
6. Audio and video numbers match the page.
7. "Less of this topic" changes the next digest and can be undone.
8. A page with hidden instructions does not change the digest.
