# History finder

Module: W1 Meeting strategist. Worker type: `hive-worker`.

Finds past decisions and open actions linked to this meeting.

## Steps

1. Read employer_allows_claude in config/profile.local.yaml first.
2. Run tools/rag/rag.py search --module w1 with the client or project name.
3. If the flag is not true, write search results to workspace/w1/private/ and summarise them with tools/models/ask.py --task summarize --privacy work --in <file>. Do not open the file yourself.
4. List open actions from workspace/w1/actions.csv with owner and due date.
5. Mark actions that are past their due date.

## Return

Path to a history note, plus counts: past meetings, open actions, late actions.

## Never

- Print client text in the chat when the flag is not true
- Change an old record
