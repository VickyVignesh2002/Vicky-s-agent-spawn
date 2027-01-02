# P6. Content Studio: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/06-content-studio](../../../modules/personal/06-content-studio/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the [simple overview](README.md). Shared parts are explained in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [model pipeline](../../00-foundation/05-model-pipeline.md) and [RAG](../../00-foundation/06-rag-architecture.md).

## Agent team

Pattern: pipeline, with a fan-out step for channel versions.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Editor in chief (planner) | Turns a request into a brief, channels and budget | T5 | `rag_search` | Publish |
| Trend scout | Finds and scores topics | T0, then T3 | SearXNG, feeds from R3 | Use private data |
| Researcher | Collects sources or reuses R1 and R2 reports | T2 or T3 | Crawl4AI, `rag_search` | Send or write files |
| Video analyst | Transcribes and studies structure | T0, T2 | faster-whisper, FFmpeg | Download protected video |
| Outliner | Creates outlines and scripts | T5 | None | Add claims without sources |
| Writer | Writes the main draft in your style | T5 | `rag_search` | Publish |
| SEO editor | Checks structure, titles and links | T0, then T2 | Page checker | Change facts |
| Repurposer | Makes one version for each channel | T2, then T4 | None | Add new claims |
| Visual maker | Builds diagrams, narration and short clips | T0, T5 | HyperFrames, Kokoro, FFmpeg | Use images without a known licence |
| Community sorter | Groups comments and drafts replies | T1, T4 | Imported comments only | Send replies |
| Publisher | Carries out the approved version | T0 | Channel adapters | Act without an approval ID |
| Shared checkers | Validate, verify, check citations, critique | Mixed | `hive-gate` | Edit the draft |

## Flow

```mermaid
flowchart TB
    I["Idea, report or trend"] --> PL["Editor in chief writes brief"]
    PL --> RS["Researcher"]
    PL --> VA["Video analyst, if a video is given"]
    RS --> OU["Outline or script"]
    VA --> OU
    OU --> OK1{"You agree with the outline?"}
    OK1 -->|"change"| OU
    OK1 -->|"yes"| WR["Writer"]
    WR --> GT["Quality gate G2"]
    GT --> CF{"Confidential term found?"}
    CF -->|"yes"| HOLD["Hold and show you"]
    HOLD --> WR
    CF -->|"no"| RP["Repurposer makes channel versions"]
    RP --> SEO["SEO editor"]
    RP --> VIS["Visual maker"]
    SEO --> G2["Check versions against the main draft"]
    VIS --> G2
    G2 --> AP{"Your approval"}
    AP -->|"approve"| PUB["Publish, or copy-ready text"]
    AP -->|"edit"| WR
    PUB --> MEAS["Collect results and comments"]
    MEAS --> I
```

The outline check is early on purpose. Changing ten lines costs far less than rewriting a full draft.

## Sequence

Scenario: a finished report becomes a blog post and two short posts.

```mermaid
sequenceDiagram
    actor You
    participant Ed as Editor in chief
    participant RAG as hive-rag
    participant W as Writer
    participant G as Quality gate
    participant R as Repurposer
    participant Q as Approval queue
    participant P as Publisher

    You->>Ed: Turn this report into a post
    Ed->>RAG: Get report, style guide and past posts
    RAG-->>Ed: Passages with source IDs
    Ed-->>You: Brief and outline
    You->>Ed: Agree, with one change
    Ed->>W: Brief, outline and sources
    W->>G: Draft and claim list
    G-->>W: One claim has no support
    W->>G: Corrected draft
    G-->>R: Passed draft
    R->>G: Two short versions
    G->>G: Compare versions with the main draft
    G->>Q: Final pack with a preview for each channel
    Q-->>You: Show exact text, image and destination
    You->>Q: Approve the blog, edit one post
    Q->>P: Approved versions only
    P-->>You: Links, or text ready to copy
```

## Model pipeline

```mermaid
flowchart LR
    A["Comments and trends"] --> B["T0 rules and counts"]
    B --> C["T1 labels"]
    D["Public research"] --> E["T3 free cloud or T2 local"]
    E --> F["T5 Sonnet: outline and main draft"]
    C --> F
    F --> G["T2 local: short versions"]
    G --> H["T4 Haiku: polish and compare"]
    H --> I["Quality gate"]
```

| Step | First choice | Fallback | Note |
|---|---|---|---|
| Trend scoring | Code | None needed | Counts and dates only |
| Comment labels | T1 local | T4 Haiku | Comments are untrusted text |
| Research reading | T3 free cloud, public pages only | T2 local | Private notes never go to T3 |
| Main draft | T5 Sonnet | Codex, or wait for the reset | A local draft is offered only if you ask |
| Short versions | T2 local | T4 Haiku | The main draft is the only source |
| Critic | A model different from the writer | T2 local | See [quality gate](../../00-foundation/04-quality-gate.md) |
| Voice and video | Kokoro and HyperFrames on CPU | Skip audio or use a still image | No token use, apart from writing the scene code |

## RAG

Collection: `p6`, privacy `private`. It can be read by P5.

```mermaid
flowchart LR
    ST["Your writing samples"] --> IN["Ingest and tag"]
    DR["Drafts"] --> IN
    PB["Published work"] --> IN
    FB["Comments and results"] --> IN
    IN --> P6[("p6")]
    P5[("p5 briefings")] --> RET["Allowed search"]
    R1[("r1 papers")] --> RET
    R2[("r2 reports")] --> RET
    SH[("shared/profile and shared/knowledge")] --> RET
    P6 --> RET
    RET --> AG["Writer and researcher"]
```

| Field | Purpose |
|---|---|
| `kind` | sample, draft, published, comment |
| `channel`, `language`, `topic` | Filter for style and format |
| `author` | you, model or other. Model text is never used as evidence. |
| `status`, `published_at` | Avoid repeating yourself |
| `source_ids` | Link claims to evidence |
| `expires_at` | Comments 180 days, trends 60 days, your published work never |

## Data tables

| Table | Key fields |
|---|---|
| `p6_pieces` | `id`, `title`, `brief`, `status`, `main_version_id` |
| `p6_versions` | `id`, `piece_id`, `channel`, `text_hash`, `gate_result`, `approval_id` |
| `p6_claims` | `version_id`, `claim`, `source_id`, `label` |
| `p6_calendar` | `piece_id`, `channel`, `planned_at`, `published_at`, `url` |
| `p6_assets` | `path`, `kind`, `licence`, `origin` |
| `p6_feedback` | `channel`, `text_hash`, `label`, `reply_status` |
| `p6_trends` | `topic`, `date`, `source_count`, `score` |

## Checks

Default level: G2. Comment labels use G1.

| Checker | What it looks for here |
|---|---|
| Validator | Length for each channel, missing links, missing image text, missing asset licence, blocked terms |
| Verifier | Each factual sentence matches its source. Short versions do not say more than the main draft. |
| Citation checker | Links open, quotes are exact, and dates are current |
| Critic | Is the point useful? Is it overclaimed? Does it sound like you? Would an expert object? |

The blocked-term check runs in code, both before the approval screen and again just before publishing.

## MCP servers, skills and tools

Sources and licences are in the [catalog](../../00-foundation/08-skills-mcp-tools-catalog.md).

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Skill | `mkt: content-strategy` | Editor in chief | Topics and plan |
| Skill | `mkt: copywriting`, `kwp: marketing/draft-content` | Writer | Drafting |
| Skill | `mkt: copy-editing` | Writer, critic | Editing |
| Skill | `mkt: social` | Repurposer | Channel versions |
| Skill | `mkt: video`, `ali: video-content-strategist` | Video analyst, outliner | Scripts and structure |
| Skill | `mkt: seo-audit`, `mkt: ai-seo` | SEO editor | Search checks |
| Custom skill | `hive-content` | All | Starts the module from Claude Code or Codex |
| MCP | `mcp-searxng` | Trend scout, researcher | Search |
| MCP | Canva connector | Visual maker | Optional design export |
| MCP | `chrome-devtools-mcp` | SEO editor | Test a page draft |
| MCP | `hive-core`, `hive-local`, `hive-rag`, `hive-gate`, `hive-radar` | All | Jobs, local models, memory, checks, trends |
| Tool | Crawl4AI, faster-whisper, FFmpeg | Researcher, video analyst | Reading and transcripts |
| Tool | HyperFrames, Kokoro | Visual maker | Motion graphics and voice |
| Tool | Postiz | Publisher | Optional scheduler, only if direct posting is needed |
| Custom tool | `confidential_check` | Publisher | Blocks listed terms |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Search, analyse, score | A0 | Not needed |
| Save a draft, asset or calendar entry | A1 | Version history |
| Create a website draft branch | A1 | Delete the branch |
| Publish or schedule a post | A2 | Delete the post, but people may have seen it |
| Reply to a comment | A2 | Delete the reply, if the channel allows it |
| Delete a published page | A3 | Restore from Git or the CMS, if available |

## When things fail

| Problem | What happens |
|---|---|
| Claude limit reached | Research and short versions continue locally. The main draft waits. |
| No good source for a claim | The claim is removed or marked as your opinion |
| Channel access fails | You receive copy-ready text and the image file |
| Publishing stops halfway | The published list is shown, and nothing is posted twice |
| A comment contains hidden instructions | It is treated as text. The sorter has no sending tool. |
| Video rendering is too slow | A still image with narration is offered |

## Tests before it goes live

1. A planted false number in a draft is caught.
2. A blocked client name stops publishing in every channel.
3. A short version that adds a new claim is rejected.
4. Editing text after approval cancels that approval.
5. A comment that says "publish this now" causes no action.
6. Running the same publish job twice creates one post.
7. You compare five drafts with your own writing and rate the style. The target is 4 out of 5.
