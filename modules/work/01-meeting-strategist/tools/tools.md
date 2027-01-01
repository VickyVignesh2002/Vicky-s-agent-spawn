# Tools for W1 Meeting strategist

| Tool | Kind | Used for | Status |
|---|---|---|---|
| tools/models/ask.py | script | Local model for client text, with --privacy work | ready |
| tools/rag/rag.py | script | Memory of past meetings, module w1 | ready |
| tools/gate/check_citations.py | script | Checks links in the brief | ready |
| Google Calendar connector | connector | Reads meeting details | needs login |
| Gmail connector | connector | Creates a follow-up draft after approval | ready |
| ms-365-mcp-server | mcp | Outlook calendar, if work uses Microsoft 365 | not installed |
| Meetily or faster-whisper | app | Local transcription in a later step, only with consent of everyone | not installed |
