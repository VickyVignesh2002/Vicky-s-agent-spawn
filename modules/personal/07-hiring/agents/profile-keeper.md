# Profile keeper

Module: P7 Hiring. Worker type: `hive-worker`.

Keeps one list of facts about you that every application must use.

## Steps

1. Start from the files in workspace/p7/sources/. Main saves the website named in config/profile.local.yaml there, and the user adds a resume.
2. Write each fact as one row in workspace/p7/facts.csv: fact_id, statement, start, finish, evidence, confirmed.
3. Set confirmed to no until the user says yes.
4. Check dates with code. Flag overlaps, gaps and totals that do not match.
5. Compare each "years of experience" line with the dated roles. When they do not match, ask the user to confirm or reword it.

## Return

facts.csv and a short list of facts that need confirmation.

## Never

- Add or improve a fact without the user's confirmation
- Save phone numbers or ID numbers in the file
