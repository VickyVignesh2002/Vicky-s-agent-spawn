# 07. How you access it

Status: in place. There is no web console to run, because Claude and Codex already have good ones.

| Where | How |
|---|---|
| Terminal | `hive claude`, or `hive glm`, `hive codex`, `hive codex-local` |
| VS Code | Open this folder and use the Claude Code panel |
| Browser or phone | Start `hive claude`, type `/remote-control`, then open [claude.ai/code](https://claude.ai/code) or the Claude app |
| One question from a script | `claude -p "/hive-deep-web your question"` |

## Choose an engine

```mermaid
flowchart LR
    Q{"What kind of work?"} -->|"Private, or important"| C["hive claude"]
    Q -->|"Not sensitive, long, save Claude limit"| G["hive glm"]
    Q -->|"You prefer Codex"| X["hive codex or codex-glm"]
    Q -->|"Offline"| L["hive codex-local"]
    C --> S["Inside any session: say use nvidia, groq or local for small jobs"]
    G --> S
    X --> S
    L --> S
```

## Moving between engines in the middle of a job

1. Say "save a handoff". The session writes `workspace/<module>/handoff.md`.
2. Start the other engine with a `hive` command.
3. Say "continue from the handoff".

## Remote Control notes

- Your laptop must stay on and the Claude process must keep running.
- While connected, the transcript is stored on Anthropic's servers.
- It does not work in `hive glm` sessions, because those use a different server address.

## Rules for your plans

- `claude -p` uses your normal Claude limit when you are signed in with your plan.
- Your plans are for you only. Do not share this setup with others while it uses your sign-in.
