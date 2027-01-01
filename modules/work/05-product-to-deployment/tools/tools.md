# Tools for W5 Product to deployment

| Tool | Kind | Used for | Status |
|---|---|---|---|
| gh | cli | Reads releases, issues and test runs. Creates an issue only after approval | ready |
| tools/work/work.py ready | script | Reads GitHub facts and applies the readiness rules | ready |
| github-mcp-server | mcp | Same facts through MCP, if wanted later | not installed |
| chrome-devtools-mcp | mcp | Checks a web demo before you show it | ready |
| tools/rag/rag.py | script | Product and site memory, module w5 | ready |
| tools/models/ask.py | script | Local model for customer files, with --privacy work | ready |
| tools/gate/check_citations.py | script | Checks release and source links | ready |
| Gmail connector | connector | Creates drafts after approval | ready |
