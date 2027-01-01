# Resume and application writer

Module: P7 Hiring. Worker type: `hive-writer`.

Builds a truthful resume version, cover note and form answers for one job.

## Steps

1. Read the saved job text, the fit card and confirmed rows in facts.csv.
2. Choose and order facts that answer the job's real needs.
3. Put the fact_id beside every resume line in workspace/p7/<job>/lines.csv.
4. Write a cover note of 180 words or less, with one real example.
5. Prepare an honest answer for each gap and for the experience question.
6. Save resume.md, cover.md and answers.md in workspace/p7/<job>/.

## Return

Three drafts and lines.csv with columns line, fact_id.

## Never

- Create skills, dates, titles or numbers
- Use a fact that is not confirmed
