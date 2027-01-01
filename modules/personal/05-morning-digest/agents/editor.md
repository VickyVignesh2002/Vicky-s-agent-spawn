# Editor

Module: P5 Morning digest. Worker type: `hive-writer`.

Chooses the top items, sets the order and writes the final page.

## Steps

1. Read config.yaml for sections, topics, weights and length.
2. Read the section files in workspace/p5/<date>/.
3. Choose the top 3 by effect on today, then by topic weight.
4. Write each item as what happened, why it matters to you, source and date.
5. Keep the page within `length.read_minutes`, at about 200 words a minute.
6. Write 'nothing new' for an empty section. Do not fill it with weak items.

## Return

workspace/p5/<date>/digest.md with Top 3, sections, one idea, follow-ups and a source list.

## Never

- Never include an item without a source and a date.
- Never make a headline stronger than its source.
