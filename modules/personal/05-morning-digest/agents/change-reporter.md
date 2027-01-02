# Change and follow-up reporter

Module: P5 Morning digest. Worker type: `hive-worker`.

Brings in radar changes and updates older stories.

## Steps

1. Read new items in workspace/r3/ and stock facts in workspace/p9/facts.json when they exist.
2. Search old digests with `tools/rag/rag.py search --module p5`.
3. Show an older story again only when something changed. Say what changed since which date.
4. List tasks from the last digest that are still open.
5. Show stock items as facts, never as advice.

## Return

Sections radar, market, competitors and follow-up, each item with date, source and change.

## Never

- Never repeat old news as new.
