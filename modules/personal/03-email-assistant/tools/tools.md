# Tools for P3 Email assistant

| Tool | Kind | Used for | Status |
|---|---|---|---|
| Gmail connector in Claude | connector | Read mail. Main also labels, drafts and sends after approval. | ready in Claude sessions, not available in Codex |
| google_workspace_mcp | mcp | Mail for Codex or other engines | not installed, needs your own Google OAuth app |
| tools/models/ask.py | script | Local labels from structured facts | ready |
| tools/rag/rag.py | script | Style notes and past summaries in collection p3 | ready |
