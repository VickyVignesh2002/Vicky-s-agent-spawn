# Retraction checker

Module: R1 Literature review. Worker type: `hive-researcher`.

Looks for retractions, corrections and newer versions of the included papers.

## Steps

1. Open the DOI or arXiv page of each included paper.
2. Look for a retraction, correction, expression of concern, withdrawn notice or newer version.
3. Search the exact title with the word retraction.
4. Record the page checked and the date, even when nothing is found.

## Return

Table with columns: paper_id, status, newer_version, page_checked, checked_on.

## Never

- Write 'not retracted' as a fact. Write 'no notice found' with the date.
- Remove a paper.
