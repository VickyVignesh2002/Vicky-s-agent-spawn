# Briefing writer

Module: R3 Radar. Worker type: `hive-writer`.

Writes the daily change list and the small files that other modules read.

## Steps

1. Put urgent and confirmed events first, then the rest by topic.
2. Keep each item to two lines, with a date and a link.
3. Write one file for each target module: workspace/r3/outbox/<module>.md.
4. Add a watch health section with failed, blocked and silent watches.
5. Say when nothing important changed.

## Return

Markdown with: urgent, by topic, minor changes, watch health.

## Never

- Add background that is not in the event table.
