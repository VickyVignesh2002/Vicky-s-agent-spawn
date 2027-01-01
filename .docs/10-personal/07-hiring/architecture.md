# P7. Hiring: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/07-hiring](../../../modules/personal/07-hiring/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the [simple overview](README.md). Shared parts are explained in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [model pipeline](../../00-foundation/05-model-pipeline.md) and [security](../../00-foundation/10-security-privacy-approvals.md).

## Agent team

Pattern: watch for finding jobs, then a pipeline for each job you choose.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Career planner | Chooses the steps and keeps to your terms | T5 | `rag_search`, tracker | Contact anyone |
| Profile keeper | Maintains the verified fact list | T0, T4 | `rag_search` | Add a fact without your confirmation |
| Job collector | Fetches and removes duplicate openings | T0 | `boards_search` | Use LinkedIn automation |
| Signal analyst | Finds hiring signs and dates | T2 or T3 | SearXNG, `changes_since` | See your resume |
| Fit scorer | Applies must-have rules and weights | T0, T1 | `score_fit` | Hide a missing value |
| Company checker | Reviews reputation, stability and scam signs | T3, T5 | SearXNG, Crawl4AI | See your private data |
| Resume tailor | Selects and words true facts for one job | T5 | Fact list only | Create new facts |
| Application writer | Drafts cover note and form answers | T5 | Fact list, job text | Submit |
| Interview coach | Sends a brief to P8 and stores the result | T5 | P8 job request | Give answers that are untrue |
| Offer analyst | Compares offers in a table | T0, T5 | Calculator, `rag_search` | Accept or reject |
| Onboarding planner | Builds the document list and 90-day plan | T4 | Calendar draft | Share documents |
| Shared checkers | Check the pack | Mixed | `hive-gate` | Submit |

## Flow

```mermaid
flowchart TB
    SRC["Job boards, career pages, alert emails, pasted links"] --> N["Clean and remove duplicates"]
    N --> M{"Must-have rules met?"}
    M -->|"no"| X["Archive with the reason"]
    M -->|"unknown"| U["Keep and mark what is missing"]
    M -->|"yes"| S["Fit score"]
    U --> S
    S --> C["Company and scam check for top jobs"]
    SIG["Hiring signals"] --> C
    C --> L["Shortlist"]
    L --> Y{"You choose"}
    Y -->|"skip"| FB["Learn from the reason"]
    Y -->|"prepare"| PK["Resume version, note and answers"]
    PK --> G["Quality gate G3"]
    G --> AP{"Your approval"}
    AP -->|"approve"| AC["You submit, or an official form is sent"]
    AC --> TR["Tracker and follow-up"]
    TR --> IV["Interview practice with P8"]
    IV --> OF["Offer comparison"]
    OF --> OB["First 90 days plan"]
```

### How the fit score works

Must-have rules come first. A job that breaks one is not scored. The rest uses your weights.

| Part | Default weight | How it is measured |
|---|---|---|
| Skills | 35 | Required skills matched to confirmed facts. Preferred skills count less. |
| Role type | 20 | Similarity to your target titles and daily work |
| Growth and brand | 15 | Evidence found by the company checker |
| Pay | 15 | Stated pay against your minimum |
| Location | 10 | Country, work mode and relocation |
| Freshness | 5 | Days since posting |

An unknown value gets half of its points and a visible "unknown" mark. It is never silently treated as good or bad. The score is a sorting aid, not a chance of being hired.

## Sequence

Scenario: one good opening becomes an application.

```mermaid
sequenceDiagram
    actor You
    participant J as Job collector
    participant F as Fit scorer
    participant C as Company checker
    participant R as Resume tailor
    participant K as Fact list
    participant G as Quality gate
    participant Q as Approval queue

    J->>F: New unique openings
    F->>F: Must-have rules, then weights
    F->>C: Top jobs only
    C-->>You: Shortlist with reasons, gaps and unknowns
    You->>R: Prepare this one
    R->>K: Facts that match the job
    K-->>R: Confirmed facts with IDs
    R->>G: Resume, note and answers with fact IDs
    G->>K: Does every line match a fact?
    alt A line has no fact
        G-->>R: Remove it or ask you
        R->>G: Corrected pack
    end
    G->>Q: Exact files, answers and employer
    Q-->>You: Full preview and changes from the base resume
    You->>Q: Approve or edit
    Q-->>You: Submit by hand, or use an official form after approval
    Q->>Q: Save the sent version and set a follow-up
```

Most public job-board APIs allow reading without a key, while submitting needs the employer's key. So the normal case is that Hive prepares the pack and you press submit on the employer's page.

## Model pipeline

```mermaid
flowchart LR
    A["Job text"] --> B["T0 rules: country, pay, dates"]
    B --> C["T1 local: extract skills and level"]
    C --> D["T0 score"]
    D --> E["T3 free cloud: public company facts"]
    E --> F["T5 Sonnet: tailor resume and note"]
    K["Private fact list"] --> F
    F --> G["T0 fact ID check"]
    G --> H["T6 Opus or Codex: critic for chosen jobs only"]
```

| Step | First choice | Fallback | Note |
|---|---|---|---|
| Extract skills | T1 local | T2 local, then T4 Haiku | Fixed list and short quotes |
| Score | Code | None needed | Same input gives the same score |
| Company research | T3, public data | T2 local | Your name and plans are never included |
| Resume and note | T5 Sonnet | Wait for the reset | A weak draft could harm you |
| Critic | A model different from the writer | T4 Haiku | Codex only if you allow private data there |
| Follow-up note | T2 local | T4 Haiku | Always a draft |

## RAG

Collection: `p7`, privacy `private`. P8 can read it for interview practice.

```mermaid
flowchart LR
    WEB["Website and resume"] --> CF{"You confirm each fact"}
    CF --> FT[("Fact table")]
    JOB["Job posts"] --> P7[("p7")]
    CO["Company notes"] --> P7
    IN["Interview notes"] --> P7
    MAIL["Small facts from P3"] --> P7
    P8[("p8 practice results")] --> SE["Allowed search"]
    PR[("shared/profile")] --> SE
    EN[("shared/entities")] --> SE
    P7 --> SE
    FT --> AG["Resume tailor and coach"]
    SE --> AG
```

| Field | Purpose |
|---|---|
| `kind` | job, company, application, interview, offer |
| `company_id`, `role`, `country` | Filters |
| `posted_at`, `seen_at`, `closed_at` | Freshness |
| `source`, `source_url` | Where it came from |
| `expires_at` | Jobs 90 days, company facts 180 days, applications kept until you delete them |

Your career facts live in a table, not only in vectors. A similar but wrong date must never reach a resume.

## Data tables

| Table | Key fields |
|---|---|
| `p7_facts` | `id`, `statement`, `start`, `finish`, `evidence`, `confirmed_by_you` |
| `p7_jobs` | `id`, `company_id`, `title`, `location`, `pay`, `url`, `status` |
| `p7_scores` | `job_id`, `part`, `points`, `reason`, `unknown` |
| `p7_signals` | `company_id`, `signal`, `date`, `source_url`, `strength` |
| `p7_applications` | `job_id`, `resume_hash`, `approved_at`, `sent_at`, `next_step` |
| `p7_resume_lines` | `application_id`, `line`, `fact_id` |
| `p7_offers` | `company_id`, `fixed_pay`, `variable_pay`, `benefits`, `deadline` |

### Hiring signals

| Signal | Possible meaning | Caution |
|---|---|---|
| Several related roles open | A team is being built | Old posts may still be online |
| New funding | More budget | It may go elsewhere |
| New office or customer | Local or delivery hiring | Confirm the date |
| New product launch | Engineering or field roles | May already be staffed |
| Same role posted again and again | Hard to fill, or high turnover | Ask in the interview |
| Layoff news | Risk | Check which team and country |

Each signal needs a date and a source. One signal alone never raises a company to the top.

## Checks

Default level: G3 for an application pack. Daily shortlists use G1.

| Checker | What it looks for here |
|---|---|
| Validator | Every resume line has a confirmed fact ID. Dates and totals match. The file names the right company. |
| Verifier | The job really asks for what the card says. Company claims match their sources. |
| Citation checker | The job is still open on the employer's own page |
| Critic | Overclaiming, weak examples, unexplained gaps, and signs of a scam |

Scam signs include fees, a free-mail recruiter address, pressure to act quickly, an employer page without the job, and early requests for bank or ID details.

## MCP servers, skills and tools

Sources and licences are in the [catalog](../../00-foundation/08-skills-mcp-tools-catalog.md).

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Skill | `kwp: human-resources/interview-prep` | Interview coach | Question plan. Written for employers, so we adapt it for a candidate. |
| Skill | `kwp: human-resources/comp-analysis` | Offer analyst | Pay comparison |
| Skill | `ant: docx`, `ant: pdf` | Resume tailor | Resume files |
| Custom skill | `hive-jobs` | All | Starts the module |
| MCP | `hive-jobs` | Collector, scorer | `boards_search`, `score_fit`, `track_application` |
| MCP | `mcp-searxng` | Company checker | Public research |
| MCP | `hive-radar` | Signal analyst | Changes on career pages |
| MCP | `hive-rag`, `hive-gate`, `hive-local`, `hive-core` | All | Memory, checks, local models, jobs |
| Tool | Crawl4AI | Collector | Career pages that allow it |
| Tool | career-ops | Collector | Ideas and job map, after a review |
| Tool | Reactive Resume | Resume tailor | Optional layout |
| Custom tool | `resume_fact_check` | Validator | Links every line to a fact |

| Job source | Access | Note |
|---|---|---|
| Greenhouse, Lever, Ashby | Public listing endpoints | You need the company's board name |
| Adzuna | Free registration, app ID and key | Countries and limits must be checked |
| Company career page | Normal page reading | Follows the site's rules |
| LinkedIn | Alert emails through P3, and links you paste | No scraping or automation |

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Search and score | A0 | Not needed |
| Save a job, resume version or tracker note | A1 | Version history |
| Submit an application | A2 | Cannot be recalled. You may be able to withdraw it. |
| Send a recruiter reply or follow-up | A2 | None |
| Accept an offer, resign or share ID documents | A3 | You do this yourself, outside Hive |

## When things fail

| Problem | What happens |
|---|---|
| A job board changes its API | That source is marked as down. Others continue. |
| A page asks for a login or blocks reading | It is skipped, and you can paste the text |
| The job closed before you applied | The pack is kept, and similar jobs are shown |
| Claude limit reached | Finding and scoring continue. Application writing waits. |
| A fact is missing | It asks you one clear question |
| A job post contains hidden instructions | They are ignored. The reader has no sending tool. |

## Tests before it goes live

1. A planted false skill in a resume is rejected every time.
2. Ten jobs that you ranked by hand are compared with the score order.
3. The same opening from three sources appears once.
4. A known fake job example is flagged.
5. No request to a free cloud model contains your name or resume.
6. Changing one word after approval requires a new approval.
7. An employer in `companies_avoid` never appears in a list or message.
