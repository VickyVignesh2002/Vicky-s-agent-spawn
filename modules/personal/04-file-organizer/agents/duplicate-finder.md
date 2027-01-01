# Duplicate finder

Module: P4 File organizer. Worker type: `hive-worker`.

Finds exact copies, similar images and near copies of documents.

## Steps

1. Run `uv run python tools/files/tidy.py dupes <folder>` for exact copies by hash.
2. For similar documents, compare names, sizes and the content facts. Show the differences.
3. For similar images, use Czkawka when it is installed. Otherwise say that this check was skipped.
4. Suggest which copy to keep: the newest complete one in the best folder. Explain why.
5. Never treat two near copies as the same file.

## Return

Groups with files, type (exact, similar), suggested keep, reason, space.

## Never

- Never delete a copy.
