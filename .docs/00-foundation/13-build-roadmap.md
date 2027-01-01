# 13. Roadmap

Status: updated on 1 January 2027 after you chose agents without an app.

## Ready now

| Part | Checked by |
|---|---|
| 10 worker and checker agents, 21 commands | Claude Code listed all of them |
| 19 modules with 132 roles and 129 tasks | A script checks roles, links, settings and approval steps |
| Model selector | Live answers from the local model, Groq, NVIDIA and Gemini. NVIDIA's image model was not available (error 503). |
| GLM through Claude Code | Live answer, with all agents and commands loaded |
| Memory with sharing rules | Tests and a live search by meaning |
| Key store and `input.html` | Tests and a browser run with a throwaway store |
| Langflow | Started once, then refused access without a login |
| LangSmith plugin | Installed for this project. Not tested, because it needs your key. |
| Open-source skills | Copied and scanned |

Four of the 129 tasks have been tried: a cited answer in R2, a mail brief in P3, a clean-up plan in P4 that was not applied, and the news part of the digest in P5. The [run book](../../RUNBOOK.md) lists the status of each module.

## Next, in this order

```mermaid
flowchart LR
    A["Your answers in input.html"] --> B["Try P4 files, P3 email, P5 digest"]
    B --> C["R1, R2, R3 research"]
    C --> D["P7 hiring, P8 interview"]
    D --> E["Work modules, after employer answer"]
    E --> F["P2 money, P9 paper trades"]
    F --> G["Optional tools"]
```

| Step | Done when |
|---|---|
| Try each module on one real task | You say the result was useful, or we fix the role file |
| Codex check | Codex is installed, signed in and lists the same agents |
| Optional tools | Installed only when a module needs them: audio, video, web crawler, meeting transcripts |
