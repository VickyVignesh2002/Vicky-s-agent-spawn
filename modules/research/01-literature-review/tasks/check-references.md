# Check references

Module: R1 Literature review. Highest action level: `A1`.

Say: "Check if the references in my paper are real and not retracted"

## Needs

- A document, BibTeX file or list of references

## Steps

1. record-keeper: split the list into single references.
2. paper-finder: find each reference and compare title, authors and year.
3. retraction-checker: check its status.
4. gate: run tools/gate/check_citations.py on the report

## Output

workspace/r1/<date>-references.md with found, mismatch, not found and status.

## Done when

- Every reference has a result
- Nothing is called fake only because it was not found
