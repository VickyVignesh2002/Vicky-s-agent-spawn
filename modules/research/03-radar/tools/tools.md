# Tools for R3 Radar

| Tool | Kind | Used for | Status |
|---|---|---|---|
| Web search and web fetch | builtin | News, rules, patents, trials and papers | ready |
| Python download and compare script | script | Written by hive-worker in workspace/r3/ on the first run | created at run time |
| tools/models/ask.py | script | Topic match and short explanations with a local model | ready for local, needs key for cloud |
| tools/gate/check_citations.py | script | Check links in the change list | ready |
| tools/rag/rag.py | script | Keep past events for r3 readers | ready |
| Claude Code /loop and /schedule | builtin | Repeat the run-checks task | ready |
| github-mcp-server or gh | mcp | Releases of tools you depend on | gh is ready, the MCP server is not installed |
| changedetection.io | app | Optional. A page watcher that runs by itself | not installed |
| arxiv-mcp-server and paper-search-mcp | mcp | Optional. Publication alerts | not installed |
| mcp-searxng and Crawl4AI | mcp | Optional. Private search and bulk reading | not installed |
