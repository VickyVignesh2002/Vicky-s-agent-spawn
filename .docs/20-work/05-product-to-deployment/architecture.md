# W5. Product to Deployment: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/05-product-to-deployment](../../../modules/work/05-product-to-deployment/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the simple view: [README.md](README.md). Shared parts are described in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [quality gate](../../00-foundation/04-quality-gate.md) and [security](../../00-foundation/10-security-privacy-approvals.md).

Team pattern: **pipeline** with a stop point between stages. W5 is mostly a conductor. It uses results from W1, W2, W3, W4 and W6 and does not repeat their work.

## Agent team

Product plans and customer details are `work` data, so the first choice is local until your employer allows Claude. T5 is used only after that.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Status collector | Reads releases, issues, tests and guides | T0 | github-mcp-server (read only) | Change a repository |
| Readiness judge | Applies the rules: ready, pilot only, not ready | T0 | SQLite | Ignore a failing rule |
| Status writer | Explains the status in simple words | T2 | None | Change the label |
| Lead matcher | Matches ready features to lead needs | T0 and T2 | `hive-rag`, W2 tables | Use leads marked do-not-contact |
| Contact writer | Drafts a message for one lead | T2 or T5 | Mail draft | Send |
| Demo planner | Makes a demo script from ready features | T2 or T5 | `hive-rag` | Show unfinished features |
| Proposal writer | Scope, price, timeline, what is not included | T5 or T2 | `hive-rag`, approved prices | Set a price |
| Deployment planner | Site survey, checklist, roll-back plan | T2 or T5 | `hive-rag` | Access customer systems |
| Handover writer | Guide, contacts, open points | T2 | `hive-rag` | Close the project |
| Feedback collector | Turns site problems into draft issues | T1 and T2 | Issue draft | Publish an issue |
| Shared gate | Checks every stage | T0 to T5 | `hive-gate` | Edit drafts |

## Flow

```mermaid
flowchart TB
    GH["Releases, issues, tests"] --> SC["Status collector"]
    MA["Manual status"] --> SC
    SC --> RJ{"Readiness judge"}
    RJ -->|"not ready"| NO["Stop and list what is missing"]
    RJ -->|"pilot only"| LM["Lead matcher, pilot customers"]
    RJ -->|"ready"| LM2["Lead matcher, all customers"]
    LM --> CW["Contact writer"]
    LM2 --> CW
    CW --> A1["You approve the message"]
    A1 --> RE{"Interested?"}
    RE -->|"no"| CL["Close and save the reason"]
    RE -->|"yes"| DP["Demo planner"]
    DP --> PW["Proposal writer"]
    PW --> A2["You approve the proposal"]
    A2 --> WN{"Accepted?"}
    WN -->|"no"| CL
    WN -->|"yes"| DL["Deployment planner"]
    DL --> HO["Handover writer"]
    HO --> FB["Feedback collector"]
    FB --> GH
    CL --> W2["Lesson goes to W2"]
```

## Sequence

```mermaid
sequenceDiagram
    actor You
    participant Core as hive-core
    participant Team as W5 team
    participant GH as GitHub, read only
    participant W2 as Lead Researcher
    participant Gate as Quality gate
    participant Mail as Mail tool

    You->>Core: Who can we offer this product to?
    Core->>Team: Start
    Team->>GH: Latest release, tests, open issues
    GH-->>Team: Facts with links and time
    Team->>Team: Code applies readiness rules
    Team->>W2: Leads that need these ready features
    W2-->>Team: Scored leads with sources
    Team->>Gate: Matches and message drafts
    Gate->>Gate: Compare each claim with the ready list
    alt Draft mentions an unfinished feature
        Gate-->>Team: Remove the claim
        Team->>Gate: Corrected draft
    end
    Gate-->>You: Three leads with reasons and drafts
    You->>Core: Approve one message
    Core->>GH: Has the status changed since the check?
    Core->>Mail: Send only if it is still true
    Mail-->>Core: Sent
    Core->>W2: Save contact history
```

The status is read again just before sending. If a critical problem appeared after the draft was made, the message returns to you.

## Model pipeline

```mermaid
flowchart LR
    F["Repository facts"] --> T0["T0 readiness rules"]
    T0 --> T2["T2 plain summary"]
    T0 --> RL["Ready list"]
    RL --> MA["T0 and T2 matching"]
    MA --> AL{"Claude allowed for work data?"}
    AL -->|"yes"| T5["T5 message and proposal"]
    AL -->|"no"| T2B["T2 message and proposal, labelled"]
    T5 --> PG["T0 promise guard"]
    T2B --> PG
    PG --> G["Gate G2 or G3"]
```

| Step | First choice | Fallback |
|---|---|---|
| Collect status | T0 through GitHub | Manual form |
| Readiness label | T0 | None. A model never decides this. |
| Matching | T0 rules and T2 reasons | T0 only |
| Message and proposal | T5 if allowed, else T2 | Template with blanks for you |
| Checklist | T2 with saved templates | Template |
| Issue drafts | T1 and T2 | Plain note |

## RAG

```mermaid
flowchart LR
    PD["Guides and release notes"] --> TG["Tag product and version"]
    PP["Approved proposals"] --> TG
    DN["Deployment notes"] --> TG
    TG --> CH["Split and embed"]
    CH --> W5[("Collection w5")]
    W5 --> RD["Readers: W5, W1, W2"]
    W1[("w1 meetings")] --> ASK["W5 questions"]
    W2[("w2 leads")] --> ASK
    W3[("w3 decisions")] --> ASK
    W4[("w4 competitors")] --> ASK
    W6[("w6 research")] --> ASK
    W5 --> ASK
```

| Item | Value |
|---|---|
| Collection | `w5`, privacy class `work` |
| Goes in | User guides, release notes, approved proposals, site surveys, deployment notes |
| Stays out | Source code, customer passwords, network secrets |
| Metadata | `product_id`, `version`, `status`, `customer_id`, `date`, `approved` |
| Read by | W5, W1, W2 |
| Expiry | Old versions rank lower after a new release. Proposals are kept for 2 years. |

The ready list is a table, not a memory search. A search could return a similar feature that is not finished.

## Data tables

| Table | Main fields |
|---|---|
| `products` | `id`, `name`, `repository`, `status_source`, `owner` |
| `status_checks` | `id`, `product_id`, `version`, `checked_at`, `label`, `failed_rules` |
| `features` | `product_id`, `name`, `state` (ready, pilot, not ready), `evidence_url`, `checked_at` |
| `opportunities` | `id`, `product_id`, `company_id`, `stage`, `match_score`, `next_step`, `next_date` |
| `proposals` | `id`, `opportunity_id`, `version`, `scope`, `excluded`, `price_ref`, `valid_until`, `approved_at` |
| `deployments` | `id`, `opportunity_id`, `site`, `survey`, `start`, `state`, `rollback_plan` |
| `deployment_steps` | `deployment_id`, `step`, `owner`, `done_at`, `proof` |

### Standard deployment checklist

| Group | Examples |
|---|---|
| Before | Hardware, power, network, accounts, backup, data permission, contact person |
| Install | Version number, settings saved, security settings, service starts after reboot |
| Test | Acceptance tests agreed with the customer, speed, alerts, wrong-input test |
| Go live | Customer approval, roll-back tested, monitoring on |
| Handover | Guide, training, support times, open points, signature by people |

## Checks

Default level is G2. Proposals and prices use G3.

| Checker | What it checks here |
|---|---|
| Validator | Each feature in a message or proposal is on the ready list for that version. Price comes from an approved entry. Dates and totals are correct. |
| Verifier | The release, test result or guide really supports the feature claim |
| Citation checker | GitHub links open and point to the named version |
| Critic | Is the match real, or only the same industry? Is there a hidden cost? Is something important missing from "not included"? Could the customer read this as a guarantee? |

## MCP servers, skills and tools

| Type | Name | Used by | Purpose |
|---|---|---|---|
| MCP | github-mcp-server | Status collector, feedback collector | Releases, tests, issues |
| MCP | chrome-devtools-mcp | Demo planner | Check that a web demo works before a meeting |
| MCP | Gmail connector, or google_workspace_mcp | Contact writer | Drafts, and approved sending |
| MCP, custom | `hive-rag`, `hive-local`, `hive-gate` | Most agents | Memory, local models, checks |
| Skill | `kwp: engineering/deploy-checklist` | Deployment planner | Release and go-live steps |
| Skill | `kwp: operations/status-report` | Status writer | Status format |
| Skill | `kwp: small-business/proposal-builder` | Proposal writer | Proposal structure |
| Skill | `kwp: sales/close-plan` | Proposal writer | Steps to a decision |
| Skill | `mkt: launch`, `mkt: offers` | Contact writer, proposal writer | Launch and offer ideas |
| Skill | `ali: contract-and-proposal-writer` | Proposal writer | Wording for scope and terms |
| Skill, custom | `hive-deploy` | All | Connects the stages |
| Custom code | `readiness_rules` | Readiness judge | Fixed label logic |
| Custom code | `promise_guard` | Gate | Compares text with the ready list |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Read repository status | A0 | Not needed |
| Move an opportunity to another stage | A1 | Move it back |
| Save a draft message or proposal | A1 | Earlier version |
| Create an issue in a repository | A2 | Close the issue |
| Send a message or proposal | A2, and G3 for proposals | None after sending |
| Agree to contract terms | A3, done by you outside Hive | None |

## When things fail

| Problem | What happens |
|---|---|
| No repository access | You enter the status by hand, and it is marked "manual" |
| Status is older than 7 days | New messages are held until it is checked again |
| Tests exist but have not run | Label becomes "not ready" or "pilot only", never "ready" |
| No lead matches | It says so and suggests search rules for W2 |
| Claude limit is reached | T2 or a template is used, with a label |
| A site test fails | Go-live is stopped, and the roll-back plan is shown |

## Tests before it goes live

1. A product with a failing required test is never labelled ready.
2. A draft that mentions an unfinished feature is blocked each time in 20 planted examples.
3. A message waits if the status changed after approval.
4. A price that is not in the approved list cannot appear in a proposal.
5. Leads on the do-not-contact list are never matched.
6. GitHub access is read only, except for approved issues.
7. One full sample case runs from status check to handover without a missing step.
