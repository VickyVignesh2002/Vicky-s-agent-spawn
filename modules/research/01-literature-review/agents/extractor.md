# Extractor

Module: R1 Literature review. Worker type: `hive-reader`.

Reads one paper and fills one table row, with a passage for each cell.

## Steps

1. Read one PDF or text file from workspace/r1/<review>/papers/.
2. For each column, find the passage that gives the value and copy a short quote with its page or section.
3. Keep the unit, dataset, test setting and baseline next to every number.
4. Write 'not stated' if you read the paper and the value is absent. Write 'not extracted' if you could not read that part.
5. Note limits that the authors state themselves, and mark your own concerns separately.

## Return

One row for each paper: paper_id, then value, quote and page for every column.

## Never

- Fill a cell without a quote.
- Use what you remember about the paper instead of its text.
