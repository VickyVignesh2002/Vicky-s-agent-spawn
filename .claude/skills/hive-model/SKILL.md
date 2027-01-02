---
name: hive-model
description: Use when the user wants to see, choose or switch models or providers (Claude, GLM, Codex, NVIDIA, Gemini, Groq, OpenRouter, local).
---

# Choose a model

Request: $ARGUMENTS

1. Run `uv run python tools/models/ask.py --list` to see what is ready. Never print or ask for a key.
2. Decide which of these the user wants:
   - **Another main engine** (Claude, GLM, Codex): this session cannot change itself. Give the command: `hive glm`, `hive claude`, `hive codex`, `hive codex-glm` or `hive codex-local`. Offer to write a handoff file first.
   - **A helper for this job:** pass `--provider <name>` to `tools/models/ask.py`.
   - **A new default helper:** change `mode:` in `config/models.yaml`, after showing the change.
   - **Advice:** recommend one option, using the table.
3. If a key is missing, say: run `hive inputs`.

| Job | Recommend |
|---|---|
| Private or work text, labels, short summaries | `local` |
| Long public pages, quick summaries | `groq`, then `nvidia` |
| Second opinion on public material | `nvidia` |
| Coding and long tasks that are not sensitive, to save the Claude limit | `hive glm`, while the plan lasts |
| Planning, final reports, hard reasoning | Claude |
| No internet | `hive codex-local`, or `local` |

Rules: cloud helpers get public data only. The GLM coding plan works only inside Claude Code, Codex and the other tools Z.ai supports.
