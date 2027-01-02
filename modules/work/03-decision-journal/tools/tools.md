# Tools for W3 Decision journal

| Tool | Kind | Used for | Status |
|---|---|---|---|
| git | cli | Reads commit history of listed projects | ready |
| tools/rag/rag.py | script | Decision memory, module w3 | ready |
| tools/models/ask.py | script | Local extraction of client text, with --privacy work | ready |
| tools/gate/check_citations.py | script | Checks links in records | ready |
| tools/work/work.py audit-add, audit-check | script | Adds a line to the audit chain, and checks that no record was changed | ready |
| github-mcp-server | mcp | Issues and pull requests. The gh command can be used first | not installed |
| Session-end hook | hook | Optional automatic sweep. It is added only if you approve the exact change | not installed |
