# 13. Roadmap

Status: updated on 1 January 2027 after you chose agents without an app.

## Ready now

| Part | Checked by |
|---|---|
| 10 worker and checker agents, 21 commands | Claude Code listed all of them |
| 19 modules with 132 roles and 129 tasks | A script checks roles, links, settings and approval steps |
| Model selector with a local model | Live text, JSON and image answers |
| Memory with sharing rules | Tests and a live search by meaning |
| Key store and `input.html` | Tests and a browser run with a throwaway store |
| Langflow | Started once, then refused access without a login |
| LangSmith plugin | Installed for this project. Not tested, because it needs your key. |
| Open-source skills | Copied and scanned |

One task, a cited answer in R2, has been run from start to end. The other 128 tasks have not been run yet.

## Next, in this order

```mermaid
flowchart LR
    A["You fill input.html"] --> B["Try P4 files, P3 email, P5 digest"]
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
| GLM check | `hive glm` answers with your key |
| Optional tools | Installed only when a module needs them: audio, video, web crawler, meeting transcripts |
