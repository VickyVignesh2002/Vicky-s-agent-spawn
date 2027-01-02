# Extract ADRs automatically

Module: W3 Decision journal. Highest action level: `A1`.

Say: "Find decisions in this project's Git history"

## Needs

- A project listed in capture.projects
- A period, such as the last 30 days

## Steps

1. decision-collector: gather and clean commits and named files
2. adr-extractor: list possible decisions with exact words
3. gate: G1. Check that each quoted line exists
4. you: accept, edit or reject each draft
5. record-keeper: save accepted records

## Output

workspace/w3/drafts/<date>.md, then accepted records

## Done when

- Every draft points to a real commit or line
- Missing reasons are marked NOT STATED
