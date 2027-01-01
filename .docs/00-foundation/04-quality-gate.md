# 04. Quality gate

Status: in place as four checker agents and `tools/gate/check_citations.py`. The `gate:` settings at the end are design ideas. The level is set in each module's `config.yaml`. These checkers are shared by all 19 modules.

## Why it exists

Language models can sound sure and still be wrong. The gate makes each result earn its way to you. The cheapest checks run first, so most mistakes are caught without using Claude.

## The four checkers

| Checker | Question it answers | How |
|---|---|---|
| Validator | Is it well formed? | Code checks the format, totals, dates, required fields and limits |
| Verifier | Does the source really say this? | Compares each claim with the saved source text |
| Citation checker | Is the source real and reachable? | Opens the link, finds the quote, checks the date and looks for retractions |
| Critic | Is the thinking sound? | Argues against the result: missing views, weak logic, bias, overconfidence |

## Flow

```mermaid
flowchart TB
    D["Draft with claims and sources"] --> V{"Validator, code only"}
    V -->|"fail"| FX["Send back with exact problems"]
    V -->|"pass"| C{"Citation checker"}
    C -->|"dead link or missing quote"| FX
    C -->|"pass"| F{"Verifier"}
    F -->|"claim not supported"| DROP["Remove the claim or mark it unverified"]
    F -->|"supported"| K{"Critic"}
    DROP --> K
    K -->|"serious problem"| FX
    K -->|"small notes"| OUT["Result with confidence and notes"]
    FX -->|"two tries at most"| D
    FX -->|"still failing"| H["Shown to you as not verified"]
```

## Levels

Full checking on every small task would waste your Claude limit. Each module has a default level, and you can change it.

| Level | What runs | Used for | Claude use |
|---|---|---|---|
| G0 | Validator only | File moves, tags, number totals | None |
| G1 | Validator and local critic | Email labels, daily digest, drafts | None or very low |
| G2 | All four | Research reports, lead facts, competitor alerts | Medium |
| G3 | All four, a second independent critic, and your approval | Stock proposals, legal topics, job applications, contracts | Highest |

## Sequence for a G2 check

```mermaid
sequenceDiagram
    participant S as Synthesizer
    participant V as Validator
    participant C as Citation checker
    participant F as Verifier
    participant K as Critic
    participant L as Audit log

    S->>V: Draft record
    V->>V: Check format, totals, dates
    V->>C: Claims and source IDs
    C->>C: Open link or saved copy, find quote
    C->>F: Claims with matching passages
    F->>F: Label supported, contradicted or unclear
    F->>K: Draft and labels
    K->>K: Search for weak logic and missing views
    K-->>S: Problems, if any
    K->>L: Final labels, scores and engines used
```

## Claim labels you will see

| Label | Meaning |
|---|---|
| Supported | At least one source says this, and the passage was found |
| Cross-checked | Two or more independent sources agree |
| Disputed | Sources disagree, and both are shown |
| Inference | The agent's own reasoning, not stated in a source |
| Unverified | No support found. Kept only if useful, and clearly marked. |

## Rules that keep checkers honest

- The critic uses a different model from the writer when one is available. For private data the choice is smaller, so the critic may be another Claude model or a local one.
- Checkers see the draft and the sources. They do not see the writer's private reasoning, which could sway them.
- Two articles that copy the same press release count as one source.
- A checker must point to the exact claim and the exact passage.
- Your corrections are saved as test cases, so the same mistake is caught next time.

## How we know the gate works

Each module gets a small set of test questions with known answers, plus some planted errors such as a fake quote. Before a prompt or model changes, the tests run again. [promptfoo](https://github.com/promptfoo/promptfoo) (MIT) runs these tests, and [Ragas](https://github.com/vibrantlabsai/ragas) (Apache-2.0) scores the RAG part.

First targets, to be adjusted after real use:

| Measure | Target |
|---|---|
| Planted fake citations caught | At least 95% |
| Claims with a working source in G2 reports | 100%, or marked unverified |
| Good drafts wrongly rejected | Under 10% |

## What the gate cannot do

It lowers the number of mistakes but does not remove them. A source can be wrong, and a checker can miss something. For legal, tax, medical and investment matters, treat the output as preparation for your own decision or for a qualified person.

## Settings

Set the level with `gate:` in the module's `config.yaml`, from `G0` to `G3`. The fixed rules, such as two repairs at most and showing unproven claims as unverified, are in `agents/RUN.md`.
