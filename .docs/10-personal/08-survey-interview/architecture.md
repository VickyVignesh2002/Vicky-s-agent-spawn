# P8. Survey, Interview and Synthetic Research: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/08-survey-interview](../../../modules/personal/08-survey-interview/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the [simple overview](README.md). Shared parts are explained in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [quality gate](../../00-foundation/04-quality-gate.md) and [RAG](../../00-foundation/06-rag-architecture.md).

## Agent team

Three paths share one team: **design** a study, **analyse** real answers, and **practise** an interview.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Research planner | Turns your goal into questions, method and sample | T5 | `rag_search` | Contact people |
| Guide writer | Writes discussion guides and surveys | T5 | None | Skip the bias check |
| Question checker | Finds leading, double and unclear questions | T0, T4 | Word rules | Rewrite without showing changes |
| Simulated respondents | Act as invented people to test the guide | T2 | TinyTroupe | Enter the real data table |
| Transcriber | Turns audio into text with times | T0 | `local_transcribe` | Send audio out |
| Privacy cleaner | Replaces names, numbers and places | T0, T1 | Pattern rules | Keep the key with the transcript |
| Coder A and Coder B | Label the same text separately | T2, T4 | Codebook | See each other's labels |
| Theme builder | Groups labels and shows quotes | T0, T5 | `local_embed` | Count simulated people |
| Mock interviewer | Asks questions and follow-ups | T5 or T2 | Voice, P7 facts | Use facts you have not confirmed |
| Answer coach | Scores content with a visible guide | T5 | Scoring guide | Judge accent or personality |
| Shared checkers | Check findings | Mixed | `hive-gate` | Change quotes |

## Flow

```mermaid
flowchart TB
    G["Your goal"] --> T{"Which path?"}
    T -->|"design"| D1["Write guide or survey"]
    D1 --> D2["Question checker"]
    D2 --> D3["Rehearse with simulated people"]
    D3 --> D4["List confusing questions"]
    D4 --> D5["Final guide for real people"]

    T -->|"analyse"| A0{"Consent saved?"}
    A0 -->|"no"| STOP["Stop and ask"]
    A0 -->|"yes"| A1["Transcribe locally"]
    A1 --> A2["Remove personal details"]
    A2 --> A3["Coder A"]
    A2 --> A4["Coder B"]
    A3 --> A5["Compare labels"]
    A4 --> A5
    A5 --> A6["You settle unclear labels"]
    A6 --> A7["Themes with quotes and counts"]
    A7 --> GT["Quality gate G2"]

    T -->|"practise"| M1["Load job and confirmed facts"]
    M1 --> M2["Ask, listen, follow up"]
    M2 --> M3["Feedback and next exercise"]
```

Simulated answers leave the design path only as a list of question problems. They have no route into the analysis path.

## Sequence

### Mock interview with voice

```mermaid
sequenceDiagram
    actor You
    participant M as Mock interviewer
    participant P7 as P7 facts
    participant V as Voice out, Kokoro
    participant S as Speech to text
    participant C as Answer coach

    You->>M: Practise for this job
    M->>P7: Job text and confirmed facts
    P7-->>M: Allowed facts
    loop Each question
        M->>V: Question text
        V-->>You: Spoken question
        You->>S: Spoken answer
        S-->>M: Text with times
        M->>V: One follow-up, if useful
        M->>C: Question and answer
        C-->>You: Scores, quote and one improvement
    end
    C->>P7: Practice summary, if you agree
```

### Analysing real interviews

```mermaid
sequenceDiagram
    actor You
    participant I as Import
    participant N as Privacy cleaner
    participant A as Coder A
    participant B as Coder B
    participant T as Theme builder
    participant G as Quality gate

    You->>I: Add files and consent record
    I->>I: Refuse files without consent
    I->>N: Transcript
    N-->>You: Preview of removed details
    par Separate coding
        N->>A: Clean text and codebook
    and
        N->>B: Clean text and codebook
    end
    A-->>T: Labels and quotes
    B-->>T: Labels and quotes
    T-->>You: Only the labels that differ
    You->>T: Your decision
    T->>G: Themes, counts and quotes
    G-->>You: Findings with limits
```

## Model pipeline

```mermaid
flowchart LR
    AU["Audio"] --> ST["faster-whisper, local"]
    ST --> PR["T0 and T1: remove personal details"]
    PR --> L1["T2 local: Coder A"]
    PR --> L2["T4 Haiku: Coder B"]
    L1 --> CP["T0: compare"]
    L2 --> CP
    CP --> TH["T5 Sonnet: themes"]
    TH --> GA["Quality gate"]
    SM["T2 local: simulated people"] --> QP["Question problems only"]
```

| Step | First choice | Fallback | Note |
|---|---|---|---|
| Transcription | faster-whisper | whisper.cpp | Audio never leaves the laptop |
| Guide writing | T5 Sonnet | T2 local with templates | The result is marked as fallback |
| Simulation | T2 local | T1 local | One respondent at a time on this laptop |
| Coding | T2 and T4, two different models | T2 and T1 | More items go to you when a weaker model is used |
| Themes | T5 Sonnet | Wait for the reset | Private text never goes to free cloud |
| Live interviewer | T5 Sonnet | T2 local with fixed questions | Voice delay must be measured |

The local speech model and local language model may not fit in 4 GB of VRAM together. The runner therefore loads them in turn, or runs speech on the CPU.

## RAG

Collection: `p8`, privacy `private`. P7 can read practice summaries.

```mermaid
flowchart LR
    GD["Guides and surveys"] --> P8R[("p8 real")]
    TR["Clean real transcripts"] --> P8R
    CB["Codebooks and themes"] --> P8R
    SY["Simulated sessions"] --> P8S[("p8 simulated, separate table")]
    P8R --> TH["Theme builder"]
    P8S --> QC["Question checker only"]
    P7[("p7 job and facts")] --> MI["Mock interviewer"]
    PR[("shared/profile")] --> MI
    PX["Practice summary"] --> P7
```

| Field | Purpose |
|---|---|
| `study_id`, `participant_code` | Group data without names |
| `origin` | `real`, `simulated` or `practice`. Required, and fixed after saving. |
| `consent_id` | Required for every real recording |
| `question_id`, `time_start` | Find the exact quote |
| `language` | Choose the speech model |
| `expires_at` | Audio 30 days by default. Transcripts follow the consent record. |

Each speaker turn stays whole when text is split, so a quote keeps its question.

## Data tables

| Table | Key fields |
|---|---|
| `p8_studies` | `id`, `goal`, `method`, `status` |
| `p8_consent` | `id`, `participant_code`, `allowed_uses`, `date`, `withdraw_date` |
| `p8_sessions` | `id`, `study_id`, `origin`, `consent_id`, `audio_path`, `delete_on` |
| `p8_codebook` | `study_id`, `code`, `meaning`, `include`, `exclude` |
| `p8_labels` | `session_id`, `quote`, `code`, `coder`, `confidence` |
| `p8_themes` | `study_id`, `name`, `people_count`, `opposing_quotes` |
| `p8_practice` | `question`, `scores`, `improvement`, `repeat_on` |

The key that links a participant code to a name is stored separately and encrypted. It is not placed in RAG.

## Checks

Default level: G2. Practice feedback uses G1.

| Checker | What it looks for here |
|---|---|
| Validator | Consent exists, origin is set, counts match unique real people, percentages are hidden for small samples |
| Verifier | Each theme is supported by its quotes, and opposing answers are shown |
| Citation checker | Each quote matches the transcript exactly, with session and time |
| Critic | Leading questions, a one-sided sample, themes that fit your hope too neatly, and claims beyond the sample |

Agreement between the two coders is shown for each code. Low agreement usually means that the code needs a clearer definition.

## MCP servers, skills and tools

Sources and licences are in the [catalog](../../00-foundation/08-skills-mcp-tools-catalog.md).

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Skill | `kwp: design/user-research` | Planner, guide writer | Study design |
| Skill | `kwp: design/research-synthesis`, `kwp: product-management/synthesize-research` | Theme builder | Findings |
| Skill | `mkt: customer-research` | Planner | Customer questions |
| Skill | `ali: interview-mapper` | Coders | Organise interviews |
| Skill | `ali: ux-researcher-designer` | Planner | Research methods |
| Custom skill | `hive-interview` | All | Starts a guide, study or mock interview |
| MCP | `hive-local` | Transcriber, coders | `local_transcribe`, `local_run`, `local_embed` |
| MCP | `hive-rag`, `hive-gate`, `hive-core` | All | Memory, checks, jobs |
| Tool | faster-whisper, Kokoro | Voice practice | Speech in and out |
| Tool | TinyTroupe | Simulated respondents | Persona rehearsal |
| Custom tool | `consent_guard` | Import | Blocks files without consent |
| Custom tool | `origin_guard` | Theme builder | Blocks simulated rows from findings |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Draft a guide, run a simulation | A0 | Not needed |
| Save labels and themes | A1 | Version history |
| Record your own practice | A1, after you press record | Delete |
| Record another person | A2, and consent is required | Delete the file |
| Send a survey or invitation | A2 | None |
| Share findings | A2 | Ask receivers to delete |
| Permanently delete a study | A3 | None |

## When things fail

| Problem | What happens |
|---|---|
| Consent is missing | The file is not processed |
| A person withdraws | Their session, labels and embeddings are deleted, and themes are counted again |
| Poor audio | Unclear words are marked and never guessed |
| The coders often disagree | It pauses and suggests a clearer codebook |
| Voice is too slow | It changes to text and keeps the session |
| Claude limit reached | Transcription and first coding continue locally. Themes wait. |

## Tests before it goes live

1. A simulated session placed in a real study is blocked.
2. A file without consent cannot be transcribed.
3. Names, phone numbers and email addresses planted in a transcript are removed.
4. Five changed quotes are all caught.
5. A survey with ten known bad questions is reviewed, and at least eight are found.
6. Deleting one participant removes the person from every table and search result.
7. A ten-minute voice session runs on this laptop, and the delay after each answer is measured.
