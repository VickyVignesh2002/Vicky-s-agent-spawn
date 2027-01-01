# Prepare an application

Module: P7 Hiring. Highest action level: `A2`.

Say: "Prepare my application for this job"

## Needs

- job link or text
- confirmed facts.csv

## Steps

1. main: save the job text and check that it is open
2. company-checker: run the company and scam check
3. fit-scorer: show matches and gaps
4. application-writer: draft resume, cover note and answers
5. gate: G3, trace every line to a confirmed fact
6. you: review and approve the final files
7. main: you submit the form, or main sends the approved email
8. main: add a row to workspace/p7/tracker.csv

## Output

workspace/p7/<job>/ with resume, cover note, answers and lines.csv

## Done when

- Every resume line has a confirmed fact_id
- Nothing was sent before approval
