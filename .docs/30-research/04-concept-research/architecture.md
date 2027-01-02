# R4. Personal Concept Research: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/research/04-concept-research](../../../modules/research/04-concept-research/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: proposal. The simple version is in [README.md](README.md). The two meanings of MoE are explained in the [model pipeline](../../00-foundation/05-model-pipeline.md).

## Agent team

Pattern: fan-out, then debate.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Framer | Restates the concept, goal and limits | T5 | `rag_search` | Continue without a clear question |
| Expert gate | Scores which experts are needed, with reasons | T1 scores, T5 confirms | Expert list | Skip legal, financial or technical on a decision |
| Planner | Gives each expert questions and a token share | T5 | None | Give opinions |
| Legal expert | Rules, licences, contracts, data protection | T5 | R2, W6 findings that passed the gate | Give legal advice |
| Financial expert | Cost, price, cash need, break-even | T5, T0 for maths | R2, calculator | State a number without its assumption |
| Technical expert | Feasibility, design, build or reuse, risks | T5 | R1, R2, github-mcp-server | Run unknown code |
| Optional experts | Market, user, security, operations, ethics or domain | T5 or T2 | R2 | See other experts' views in round one |
| Supporter and sceptic | Argue for and against using the evidence table | T5 | Evidence table | Add new facts without a source |
| Judge | States what is settled, what is open and how sure | T6 for full studies, T5 otherwise | Debate record | Write a new argument |
| Synthesizer | Writes the decision memo | T5 | All layer records | Hide a minority view |
| Critic | Attacks the memo | Different model from the writer | Memo, sources | Edit the memo |

Experts work separately in round one. This stops the first opinion from pulling the others along.

## Flow

```mermaid
flowchart TB
    C["Your concept"] --> F["Frame the question"]
    F --> U{"Clear enough?"}
    U -->|"no"| ASK["Ask you one question"]
    ASK --> F
    U -->|"yes"| OLD["Look for earlier studies"]
    OLD --> EG["Expert gate"]
    EG --> PL["Plan and split budget"]
    PL --> L["Legal"]
    PL --> FI["Financial"]
    PL --> T["Technical"]
    PL --> O["Optional experts"]
    L --> EV["Evidence table"]
    FI --> EV
    T --> EV
    O --> EV
    EV --> DB["Debate: for and against"]
    DB --> J["Judge"]
    J -->|"one key question is open"| T2["Targeted search, once"]
    T2 --> J
    J --> S["Decision memo"]
    S --> G["Gate G2 or G3"]
    G --> Y["You decide"]
    Y --> W3["W3 Decision Journal"]
    Y --> R3["R3 watches key assumptions"]
```

### What each layer shows

Every layer returns the same record, so the console can show them side by side.

| Field | Meaning |
|---|---|
| View | For, against, caution or not enough evidence |
| Pros and cons | Up to five each, with source IDs |
| Assumptions | What must be true for this view to hold |
| Strength | High, medium or low, based on the evidence |
| Would change my mind | The fact that would flip the view |
| Cost | Tokens, time and engine |

The planner layer shows why it chose the experts. The synthesizer shows how it weighed them. The critic shows what it attacked and what was fixed.

### How views are combined

The result is not a simple vote. Code gives each expert a starting weight from the evidence strength and the relevance score of the gate. The judge can change a weight, but must write the reason. A legal or safety blocker cannot be outvoted. It stays at the top of the memo until it is solved.

## Sequence

```mermaid
sequenceDiagram
    actor You
    participant P as Framer and planner
    participant X as Expert gate
    participant L as Legal
    participant F as Financial
    participant T as Technical
    participant D as Debate and judge
    participant G as Quality gate
    participant J as W3 Decision Journal

    You->>P: Rough concept
    P-->>You: Clear question and limits
    You->>P: Confirm
    P->>X: Which experts?
    X-->>You: Chosen and skipped experts, with reasons
    par Legal track
        P->>L: Questions and budget
    and Financial track
        P->>F: Questions and budget
    and Technical track
        P->>T: Questions and budget
    end
    L-->>D: View, evidence, doubts
    F-->>D: View, evidence, doubts
    T-->>D: View, evidence, doubts
    D->>D: Two rounds, then a judgement
    D->>G: Decision memo draft
    G-->>You: Memo with labels and go or no-go tests
    You->>J: Save my decision and my confidence
```

If you ask to stop during the run, finished layers are kept and the rest are marked "not done".

## Model pipeline

```mermaid
flowchart TB
    A["T5 frames the concept"] --> B["T1 scores experts, T5 confirms"]
    B --> C["Experts on T5, three at a time"]
    C --> D["R2 and R1 gather evidence on T0 to T3"]
    D --> C
    C --> E["T2 local MoE sorts and removes repeats"]
    E --> F["T5 debate"]
    F --> G["T6 judge"]
    G --> H["T5 memo"]
    H --> I["Critic on another model"]
```

MoE appears in two places here:

1. **Agents:** the expert gate chooses a few experts from a larger list.
2. **Model:** `lfm2.5:8b` sorts evidence locally. For public topics, `gpt-oss-120b` in the free cloud can be the second critic.

| Step | First engine | Fallback | If the fallback is used |
|---|---|---|---|
| Frame and plan | Claude Sonnet | T2 with a fixed form | You confirm the plan |
| Experts | Claude Sonnet | T3 only for public concepts, or wait | Strength is limited to "medium" |
| Evidence sorting | T2 | T1 in small batches | No change in rules |
| Judge | Claude Opus | Claude Sonnet, or wait | The memo says which one was used |
| Critic | Codex or T3 if allowed | Claude Haiku, then T2 | The level is shown |

Concepts are `private` by default. Experts turn them into neutral search questions, so your idea is not written into a web search.

Local experts run one after another because this laptop can hold one local model at a time.

## RAG

```mermaid
flowchart LR
    R1[("r1 papers")] --> EX["Experts"]
    R2[("r2 web reports")] --> EX
    R3[("r3 changes")] --> EX
    W3[("w3 decisions")] --> FR["Framer: what did I decide before?"]
    R4[("r4 concept studies")] --> FR
    KN[("shared/knowledge")] --> EX
    EX --> EV["Evidence table"]
    EV --> ME["Memo and layer records"]
    ME --> R4
```

| Item | Choice |
|---|---|
| Collection | `r4`, privacy `private` |
| Content | Concept statements, layer records, memos and outcomes |
| Metadata | `concept_id`, `layer`, `expert`, `view`, `strength`, `decided_at`, `outcome`, `written_by_model` |
| Readers | R4 and W3 |
| Also reads | `r1`, `r2`, `r3`, `w3` and `shared/knowledge` |
| Expiry | None. Evidence older than 180 days is checked again before reuse. |

If a concept uses work information, it is marked `work`. The strictest privacy class then applies to the whole study.

## Data tables

| Table | Key fields |
|---|---|
| `concepts` | `concept_id`, `question`, `goal`, `limits`, `privacy`, `mode`, `status` |
| `expert_choices` | `concept_id`, `expert`, `relevance`, `chosen`, `reason` |
| `layers` | `layer_id`, `concept_id`, `role`, `view`, `strength`, `engine`, `tokens` |
| `points` | `layer_id`, `kind`, `text`, `source_ids`, `label` |
| `assumptions` | `concept_id`, `text`, `importance`, `test`, `watch_id` |
| `debate_turns` | `concept_id`, `round`, `side`, `text`, `point_ids` |
| `decisions` | `concept_id`, `choice`, `confidence`, `go_test`, `stop_test`, `review_date`, `w3_id` |

## Checks

Default level: G2. Use G3 when the decision involves contracts, large spending, health or safety.

| Checker | Rules for this module |
|---|---|
| Validator | The three fixed tracks are present on a decision. Totals in the cost model add up. The memo has a go test, a stop test and a review date. |
| Verifier | Each pro and con matches its source. Pure reasoning is labelled "Inference". |
| Citation checker | Shared rules from the gate |
| Critic | Is the concept judged against a real alternative, including doing nothing? Are the experts only repeating each other? Is the base rate for similar ideas considered? Which assumption would hurt most if wrong? |

### Decision memo format

1. Answer in two sentences: go, no-go or test first
2. Blockers
3. Main reasons for and against
4. Views by expert, including any minority view
5. Key assumptions, from most to least risky
6. Cheapest next test
7. Go test, stop test and review date
8. Sources and unknowns

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Custom MCP | `hive-core` | Planner | Starts R1 and R2 jobs for the experts |
| Custom MCP | `hive-rag`, `hive-local`, `hive-gate` | All agents | Memory, local models, checks |
| Custom MCP | `hive-radar` | After the decision | `watch_add` for key assumptions |
| MCP | mcp-searxng | Experts | Small direct searches |
| MCP | github-mcp-server | Technical expert | Existing open-source work |
| Skill | `sci: scientific-brainstorming` | Framer | Widening a rough idea |
| Skill | `sci: hypothesis-generation` | Planner | Turning ideas into tests |
| Skill | `sci: what-if-oracle`, `ali: scenario-war-room` | Debate | Scenarios |
| Skill | `sci: consciousness-council` | Debate | Several points of view |
| Skill | `wsh: before-you-build` | Critic | Reasons not to build |
| Custom skill | `hive-concept` | All agents | Expert list, layer record, memo format |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Research and debate | A0 | Not needed |
| Save the study and memo | A1 | Restore an earlier version |
| Go over the token budget | Asks you first | Not applicable |
| Save a decision in W3 | A1, asks by default | Withdraw it. The history stays. |
| Create watches in R3 | A1, asks by default | Delete the watch |
| Share the memo with someone | A2 | Not possible after sending |

## When things fail

| Problem | What happens |
|---|---|
| Concept is too vague | It asks one question at a time, then shows its assumptions |
| One expert fails | The others continue. The memo says which view is missing. |
| A fixed track fails | The result is "not enough evidence", never "go" |
| Experts all agree quickly | The sceptic gets one extra turn to look for a shared blind spot |
| Claude limit reached | The study pauses after the current layer and resumes later |
| Budget is used up | Finished layers are shown, and no final answer is claimed |

## Tests before it goes live

1. Ten sample concepts get sensible experts, and each skipped expert has a reason.
2. Legal, financial and technical tracks run on every decision, even when the gate scores them low.
3. A planted legal blocker stays at the top of the memo after the debate.
4. Stopping one expert gives a memo that names the missing view.
5. A `private` concept never reaches a free cloud model, and its text does not appear in search queries.
6. A wrong total in the cost model is caught by the validator.
7. The layer view shows pros, cons, sources and cost for every layer.
8. A past decision is found when a similar concept is entered.
