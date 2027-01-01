# Smart templates

Module: P3 Email assistant. Highest action level: `A1`.

Say: "Save this reply as a template called Interview yes"

## Needs

- A reply or a description

## Steps

1. draft-writer: replace names, dates and amounts with blanks
2. main: save it in workspace/p3/templates/
3. gate: G0, check that no personal detail is left in the template

## Output

workspace/p3/templates/<name>.md

## Done when

- Each blank has a clear name
- The template works on one sample
