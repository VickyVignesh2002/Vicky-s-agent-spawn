# Summaries and daily brief

Module: P3 Email assistant. Highest action level: `A1`.

Say: "What needs my answer today?"

## Needs

- Gmail connector in Claude

## Steps

1. mail-fetcher: collect unread and VIP threads
2. thread-summarizer: shorten each thread that needs an answer
3. follow-up-tracker: add overdue replies and promises
4. gate: G1, compare dates and amounts with the thread
5. main: save small facts for P2, P5 and P7 in workspace/p3/facts.csv

## Output

workspace/p3/brief-YYYY-MM-DD.md, at most one page

## Done when

- Each item says who waits for what
- facts.csv holds facts and no mail text
