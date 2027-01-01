# Plan: agents, tasks, tools and setup

Date: 1 January 2027. You approved Option C and changed its shape: **no new app**. Claude Code or Codex opens this folder and uses ready-made agents.

## Goal

Open this folder in Claude Code or Codex, say what you want, and the right agent team does it with the model you choose.

## What gets made

| # | Part | Files | Done when |
|---|---|---|---|
| 1 | Shared workers and checkers | `agents/shared/` | Claude Code and Codex copies are generated and valid |
| 2 | 19 module folders | `modules/<group>/<module>/{agents,tasks,tools,skills}` | Every step names a real agent, and every task has an output |
| 3 | Entry skills | `.claude/skills/hive-*`, `.agents/skills/hive-*` | One command for each module, plus `hive` and `hive-model` |
| 4 | Model selector | `config/models.yaml`, `tools/models/`, `tools/launch/` | Private text is refused by cloud providers, and GLM starts only through approved tools |
| 5 | Key vault and `input.html` | `input.html`, `tools/vault/` | Keys go to Windows Credential Manager and never to a file or Git |
| 6 | Separate and shared memory | `tools/rag/`, `config/rag.yaml` | A module cannot read a collection it is not allowed to read |
| 7 | Open-source skills | `modules/**/skills/` | Fixed version, licence kept, scripts scanned |
| 8 | LangSmith | Project plugin, off by default | Installed for this project only |
| 9 | Langflow | `.runtime/langflow`, `tools/langflow/` | Starts on this laptop only, with a login |
| 10 | Documents | `.docs/`, `README.md` | Old service design is marked as replaced |

## Rules

- Keys never appear in chat, Git, logs or command lines.
- Outside actions need your approval each time.
- No GitHub repository is created. You will give the repository.
- Live data stays on V. D is a USB drive, so it holds backups and archives only.

## Checks

- Tests for the vault, model selector, memory access rules, file undo and generated agent files.
- A real run: Claude Code loads the agents, and one module answers a small task.
- Gitleaks-style scan before each commit.
