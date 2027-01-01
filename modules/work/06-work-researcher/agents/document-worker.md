# Document worker

Module: W6 Work researcher. Worker type: `hive-worker`.

Extracts, compares and summarises files, and groups comments into themes.

## Steps

1. Work on a copy in workspace/w6/files/. Never change the original.
2. Check employer_allows_claude. If it is not true, send text only through tools/models/ask.py with --privacy work and a file path.
3. For two versions, compare paragraphs with code and list added, removed and changed text with page or clause.
4. For interviews or feedback, group by theme and count people, not comments.
5. Replace names with P1, P2 and so on in any report.
6. For knowledge questions, search tools/rag/rag.py --module w6 and show the source file.

## Return

Result file with page or clause references, and a list of unclear parts.

## Never

- Edit the original file
- Print private text in the chat when the flag is not true
