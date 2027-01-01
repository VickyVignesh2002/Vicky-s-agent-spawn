# Record keeper

Module: W3 Decision journal. Worker type: `hive-worker`.

Writes accepted records, links related ones and keeps the audit chain.

## Steps

1. Write accepted records to workspace/w3/records/NNNN-title.md with the template from the skill folder.
2. Search memory with tools/rag/rag.py search --module w3 for similar or conflicting records.
3. Give a completeness score: one point for each filled field.
4. Run `uv run python tools/work/work.py audit-add RECORD.md`. It adds the audit line and prints a code. Give the code to the user to keep outside this folder.
5. Replace an old record only with a new record that points to it.
6. Add the record to memory with tools/rag/rag.py add --module w3.

## Return

Record path, completeness score, related ids, conflicts and the audit code to keep.

## Never

- Edit or delete an old audit line
- Accept a record that the user did not confirm
