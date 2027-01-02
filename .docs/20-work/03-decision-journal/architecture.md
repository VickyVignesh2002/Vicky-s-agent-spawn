# W3. Decision Journal: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/03-decision-journal](../../../modules/work/03-decision-journal/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the simple view: [README.md](README.md). Shared parts are described in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [quality gate](../../00-foundation/04-quality-gate.md) and [RAG](../../00-foundation/06-rag-architecture.md).

Team pattern: **pipeline** for capture, and a small **debate** for the bias audit.

## Agent team

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Collector | Gathers new session text, commits and meeting items | T0 | Files in listed projects, Git | Read other folders |
| Secret filter | Removes keys and personal data | T0 | Gitleaks rules | Be skipped |
| Spotter | Finds sentences that look like decisions | T1 | None | Create a record |
| Extractor | Fills the ADR fields and links the original words | T2 or T5 | `hive-rag` | Invent a missing reason |
| Linker | Finds older records that match or conflict | T0 and T1 | `hive-rag` | Change old records |
| Bias auditor | Looks for one-sided thinking and missing options | T5 or T2 | None | Change the decision |
| Opposite voice | Argues for the best rejected option | T5 or T2 | None | Have the last word |
| Calibration worker | Calculates the scores | T0 | SQLite | Use a model for maths |
| Review coach | Runs the post-mortem questions | T2 or T5 | `hive-rag` | Fill in results for you |
| Shared gate | Checks records | T0 to T5 | `hive-gate` | Accept a record |

## Flow

```mermaid
flowchart TB
    A["Session ends"] --> C["Collector"]
    B["Git commits"] --> C
    M["Meeting decisions from W1"] --> C
    N["Typed or spoken note"] --> C
    C --> SF["Secret filter"]
    SF --> SP["Spotter"]
    SP -->|"nothing found"| X["Stop"]
    SP -->|"possible decision"| EX["Extractor"]
    EX --> LK["Linker"]
    LK --> DU{"Same as an older record?"}
    DU -->|"yes"| UP["Suggest an update or replacement"]
    DU -->|"no"| BI["Bias auditor and opposite voice"]
    UP --> GA["Gate"]
    BI --> GA
    GA --> YOU{"You confirm?"}
    YOU -->|"yes"| SA["Save record, file and audit entry"]
    YOU -->|"no"| RJ["Discard and learn the pattern"]
    SA --> RV["Review date"]
    RV --> PM["Post-mortem"]
    PM --> CA["Calibration"]
```

## Sequence

This shows the end-of-session sweep. The hook is a proposal. It would only put a job in the queue, so closing a session stays fast.

```mermaid
sequenceDiagram
    participant CC as Claude Code
    participant Hook as Session-end hook
    participant Core as hive-core
    participant Team as Decision team
    participant RAG as hive-rag
    participant Gate as Quality gate
    actor You
    participant Git as Project folder

    CC->>Hook: Session finished
    Hook->>Core: Add sweep job with session path
    Hook-->>CC: Return at once
    Core->>Core: Is this project on the allowed list?
    Core->>Team: Start when the laptop is free
    Team->>Team: Remove secrets and find decisions
    Team->>RAG: Any older record like this?
    RAG-->>Team: Record 009 is similar
    Team->>Gate: Draft with quoted lines
    Gate-->>You: One card for each possible decision
    You->>Core: Confirm, add "75% sure"
    Core->>Git: Write the record file
    Core->>Core: Add a linked audit entry
```

## Model pipeline

```mermaid
flowchart LR
    TX["Session or commit text"] --> R["Code: keep only useful turns"]
    R --> T1["T1 yes or no: is there a decision?"]
    T1 -->|"no"| ST["Stop, no more cost"]
    T1 -->|"yes"| T2["T2 fill the fields"]
    T2 --> HD{"Hard to undo?"}
    HD -->|"no"| G1["Gate G1"]
    HD -->|"yes"| AL{"Claude allowed for this project?"}
    AL -->|"yes"| T5["T5 bias audit"]
    AL -->|"no"| T2B["T2 bias audit"]
    T5 --> G2["Gate G2"]
    T2B --> G2
```

| Step | First choice | Fallback |
|---|---|---|
| Spotting | T1 | Keyword rules such as "we will use" and "instead of" |
| Extraction | T2 | T5 if allowed, or a form for you |
| Bias audit | T5 or T2 | A fixed checklist |
| Calibration and audit chain | T0 | None needed |
| Post-mortem | T2 or T5 | Question list |

The long session text is read by code and a local model. Claude sees only the short draft, so a daily sweep should use few Claude tokens.

## RAG

```mermaid
flowchart LR
    RE["Confirmed records"] --> CH["Keep each record in one piece"]
    RV["Post-mortems"] --> CH
    CH --> EM["bge-m3 embeddings"]
    EM --> W3[("Collection w3")]
    W3 --> RD["Readers: W3, W1, W5, W6, R4"]
    W1[("w1 meetings")] --> ASK["W3 questions"]
    W6[("w6 research")] --> ASK
    R4[("r4 concepts")] --> ASK
    W3 --> ASK
```

| Item | Value |
|---|---|
| Collection | `w3`, privacy class `work`, or `private` for your own projects |
| Goes in | Confirmed records, replaced records, post-mortems |
| Stays out | Full session transcripts and unconfirmed drafts |
| Metadata | `decision_id`, `type`, `project`, `date`, `status`, `reversal_cost`, `replaced_by` |
| Read by | W3, W1, W5, W6, R4 |
| Expiry | None. Replaced records stay and rank lower. |

## Data tables

| Table | Main fields |
|---|---|
| `decisions` | `id`, `title`, `type`, `project`, `problem`, `choice`, `reasons`, `owner`, `decided_on`, `status`, `reversal_cost` |
| `decision_options` | `decision_id`, `option`, `good`, `bad`, `chosen` |
| `decision_sources` | `decision_id`, `kind` (session, commit, meeting), `ref`, `quote` |
| `predictions` | `id`, `decision_id`, `statement`, `probability`, `check_on`, `outcome` (0 or 1), `checked_on` |
| `reviews` | `id`, `decision_id`, `process_score`, `result_score`, `surprise`, `lesson` |
| `audit_log` | `seq`, `time`, `actor`, `action`, `record_hash`, `previous_hash` |

### How calibration works

Each prediction must be something that can be checked, such as "The pilot will run without a restart for 30 days". You give a probability. Later you mark it as happened or not.

The main score is the Brier score: the average of (probability minus outcome) squared. Zero is perfect. Always saying 50% gives 0.25. The chart also groups predictions, so you can see whether your "80%" really means 80%.

### How the audit trail works

```mermaid
flowchart LR
    E1["Entry 1, hash A"] --> E2["Entry 2 contains hash A, hash B"]
    E2 --> E3["Entry 3 contains hash B, hash C"]
    E3 --> CK["Check: recalculate from the start"]
```

If someone changes an old entry, every later hash stops matching. The newest hash is also saved in a Git commit, which makes a full rewrite easier to notice.

## Checks

Default level is G1. Decisions marked hard to undo use G2. At G1, code checks that references and quoted lines exist, and the local critic runs. The full verifier and citation checker run at G2.

| Checker | What it checks here |
|---|---|
| Validator | Problem, at least two options, reason, owner, date and review date are present. Probability is between 0 and 1. |
| Verifier | The quoted lines support the decision and its reason |
| Citation checker | The session, commit or meeting reference exists |
| Critic | The bias questions below |

Questions for the bias and blind-spot audit:

- Was "do nothing" considered?
- Is there evidence against the choice, and was it recorded?
- Is the main reason "we already spent time on it"?
- Is this based on one recent event or one loud opinion?
- Who is affected but was not asked?
- What would make this choice wrong in six months?
- Is the confidence higher than your past results support?

The auditor reports possible bias as a question. It does not claim to know what you were thinking.

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP | github-mcp-server | Collector | Pull requests and issues, for allowed repositories |
| MCP, custom | `hive-rag`, `hive-local`, `hive-gate` | Most agents | Memory, local models, checks |
| Skill | `wsh: architecture-decision-records` | Extractor | ADR format |
| Skill | `wsh: signed-audit-trails-recipe` | Audit trail | Ideas for linked and signed entries |
| Skill | `kwp: engineering/architecture` | Extractor | Architecture trade-offs |
| Skill | `ali: decision-logger` | Extractor | Logging pattern |
| Skill | `ali: postmortem` | Review coach | Review questions |
| Skill | `ali: stress-test`, `ali: challenge` | Bias auditor, opposite voice | Arguments against the choice |
| Skill, custom | `hive-decisions` | All | Connects capture, audit and review |
| Tool | Gitleaks | Secret filter | Finds keys before text is stored |
| Custom code | Session-end hook (proposed) | Claude Code | Queues a sweep |
| Custom code | `brier_score`, `audit_chain_check` | Calibration, audit | Exact maths, no model |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Read allowed sessions and Git history | A0 | Not needed |
| Create a draft record | A1 | Discard |
| Accept a record and write the file | A1, after you confirm | New entry that replaces it |
| Commit the record to your own project | A1 | Git revert |
| Push or share a record with others | A2 | None after sharing |
| Install the session-end hook | Asked once, with the exact change shown | Remove the hook |
| Delete a record forever | A3 | None. The audit log keeps a deletion entry. |

## When things fail

| Problem | What happens |
|---|---|
| The hook is not installed or fails | The daily sweep finds the session |
| A session is very long | It is processed in parts, and only matching parts go further |
| The reason was never stated | The field shows "not recorded", and you are asked |
| Too many false finds | Rejected cards become examples for the spotter |
| The audit chain does not match | Writing stops, and the first broken entry is shown |
| You skip reviews | They are grouped into one weekly reminder |

## Tests before it goes live

1. In 10 sample sessions with 15 known decisions, at least 12 are found.
2. Chat about ideas without a choice creates no record.
3. A planted API key never reaches the database or a model.
4. A project outside the list is never read.
5. Brier score matches a hand-made calculation.
6. Changing one old audit entry is detected.
7. Closing a Claude Code session is not noticeably slower with the hook on.
8. A missing reason is asked for, not invented.
