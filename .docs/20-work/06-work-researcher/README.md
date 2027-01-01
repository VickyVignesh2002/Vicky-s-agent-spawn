# W6. Work Researcher

> **Update, 1 January 2027:** this module now exists as agent files in [modules/work/06-work-researcher](../../../modules/work/06-work-researcher/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

You wrote "Lear researcher". I read this as a research desk for work questions. Please correct me if you meant something else.

## In simple terms

This helper answers serious work questions with sources. You ask about a law, a contract, a market, a technical design or a pile of documents. A small team of specialists reads the right material, and the answer shows where each fact comes from and how sure it is.

## What it covers

| Part | What it does | From |
|---|---|---|
| Legal | Explains rules and contract points, with country and date | Your list |
| Compliance | Compares your situation with a rule set and lists gaps | Your list |
| Finance | Reads financial statements, explains ratios and cost questions | Your list |
| Market, competitive and sales intelligence | Market size, buyers, trends and rivals, using W4 and W2 | Your list |
| Enterprise and architecture | Compares technical options, vendors and system designs | Your list |
| Knowledge work | Finds answers in your own approved documents | Your list |
| Qualitative work | Finds themes in interviews, feedback and open answers | Your list |
| Document workflows | Compares versions, extracts fields and builds summaries | Your list |
| Practical guardrails | Shows limits, risk level, and when to ask a professional | Your list |
| Question check | Asks one or two short questions when a request is unclear | Added by me |
| "What we do not know" section | Lists gaps in every report | Added by me |
| Recheck date | Reminds you when a rule or number may be out of date | Added by me |

## How it helps you

Example: you ask "Can we keep camera recordings of workers at a factory in Oman?" The answer starts with a short summary and a risk level. It then lists the rules it found, each with country, date and a link to the official text. It also says which point is unclear and gives you three questions to ask a lawyer.

- You are better prepared before you pay for or ask a professional.
- Long documents become short answers with page numbers.
- Architecture choices are compared in one fair table.
- Research can be used again, because it is saved with dates.

## What you will see

The content is an example.

```text
+---------------------------------------------------------------------+
| WORK RESEARCH    [Ask a work question...                   ] [Run]  |
| Area: (Auto) Legal Finance Market Architecture Documents            |
| Country: [Oman]       Depth: ( ) Quick  (o) Standard  ( ) Deep      |
+---------------------------------------------------------------------+
| ANSWER                                        Risk level: HIGH      |
| Short answer in three lines...                                      |
|                                                                     |
| 1. Notice to workers is needed      Supported     Oman, 2 sources   |
| 2. Maximum storage time             Unverified    no official text  |
|                                                                     |
| Not known: rule for contractors                                     |
| Ask a lawyer: 3 questions ready     [Copy]                          |
| Check again on: 1 July                                              |
+---------------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| Hive core and research engine [R2](../../30-research/02-deep-web/README.md) | Search, reading and cited reports | Not built |
| W3 decisions and W4 competitors | Context for your work | Not built |
| SearXNG, Crawl4AI and Docling | Search, page reading, document conversion | Not installed |
| Official sources for each country | Legal facts need primary text | Must be listed and checked for each country |
| Permission from your employer | Contracts and client files are work data | Not confirmed |
| A qualified person for final advice | Legal, tax and audit decisions | You arrange this |

## How to configure it

```yaml
# config/modules/w6.yaml
enabled: true
engine: local                  # for your own documents
public_research_engine: auto   # for public web sources
privacy: work
gate: G2
areas:
  legal:        { gate: G3, countries: [OM, IN] }
  compliance:   { gate: G3, rule_sets: [] }
  finance:      { gate: G2 }
  market:       { gate: G2, use_modules: [w4] }
  architecture: { gate: G2, save_choice_to: w3 }
  documents:    { gate: G1, max_pages: 300 }
report:
  depth: standard              # quick, standard or deep
  max_pages: 3
  always_show: [risk_level, unknowns, recheck_date]
sources:
  prefer: [official, standards, company_filings]
  max_age_months: 24
approval: { A0: auto, A1: auto, A2: ask, A3: ask }
```

| You want | Change |
|---|---|
| Add a country | Add its code to `countries` |
| Add a rule set, such as GDPR | Add it to `rule_sets` |
| Shorter answers | `max_pages: 1` or `depth: quick` |
| Only recent sources | Lower `max_age_months` |
| Fully offline document work | Keep `engine: local` and choose **Documents** |

## What it will not do

- It does not give legal, tax, audit or investment advice. It prepares you to ask the right person.
- It will not state a legal rule without a country, a date and a source. Without them, the rule is marked unverified.
- It may miss unpublished rules, court practice and very recent changes.
- Automatic translation of law can be wrong. The original text is always linked.
- Small local models can misread long contracts. Important clauses are shown in their original words.
- It will not send documents to outside experts by itself.

## Questions for you

| Question | Default until you answer |
|---|---|
| Is this the right meaning of "Lear researcher"? | Yes |
| Which countries matter for legal and compliance questions? | Oman and India |
| Which areas do you need first? | Architecture and documents, because they carry less risk |
| Which rule sets apply to your clients? | None chosen |
| May it read contracts and client files with Claude? | No, local models only |
