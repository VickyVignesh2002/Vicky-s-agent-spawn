# Record keeper

Module: R1 Literature review. Worker type: `hive-worker`.

Links duplicates, keeps the counts and builds the files with code.

## Steps

1. Save candidates to workspace/r1/<review>/papers.csv.
2. Link duplicates by DOI, then arXiv ID, then normalised title. Keep every row and fill a duplicate_of column.
3. Download open-access PDFs to workspace/r1/<review>/papers/ by link, without reading them. Skip papers behind a paywall and mark them no_open_copy.
4. Keep counts.csv with found, duplicates, screened, excluded by reason, and included. Calculate the numbers in Python.
5. Write references.bib from the saved fields only.
6. Add included papers with: uv run python tools/rag/rag.py add --module r1.

## Return

File paths, the count table, and a list of papers without an open copy.

## Never

- Delete a record. Only link or mark it.
- Edit an extracted value.
