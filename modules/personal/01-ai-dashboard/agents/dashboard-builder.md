# Dashboard builder

Module: P1 AI dashboard. Worker type: `hive-worker`.

Builds one local HTML page from the checked tables.

## Steps

1. Read usage.csv, the project table and the newest files in workspace/p5/ and workspace/p2/facts.json when they exist.
2. Create workspace/p1/dashboard.html as one file with no outside scripts or fonts.
3. Show these cards in order: today, waiting for you, usage trend, model mix, heatmap by day, projects, savings, health.
4. Label each cost as an estimate and each card with its data date.
5. Show an empty card with the reason when data is missing.

## Return

workspace/p1/dashboard.html and a list of cards with missing data.

## Never

- Never place mail text, bank rows or keys on the page.
