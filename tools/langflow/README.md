# Langflow

Langflow is a visual canvas for drawing and trying flows. It is optional. The agents in this project do not need it.

| Question | Answer |
|---|---|
| Installed? | Yes, version 1.14.1, in `.runtime/langflow` |
| Start | `hive langflow`, then open http://127.0.0.1:7860 |
| Sign in | User `langflow`. Run `hive langflow-password` to copy the password. |
| Stop | Press Ctrl+C in its terminal |
| Who can reach it | Only this laptop |
| Memory | The makers recommend 4 GB of RAM. Close it when you are done. |

## Good uses

- Draw a flow to understand it, before writing it as a task file.
- Try a small chain with Ollama: add the Ollama component and use `http://127.0.0.1:11434`.

## Rules

- Do not change the address to `0.0.0.0`. Langflow had several critical security problems in 2026, and a flow can run code.
- Do not import flows from people you do not know.
- Check [its advisories](https://github.com/langflow-ai/langflow/security/advisories) before an update.
- Keys typed into Langflow are stored in its own encrypted database. Add only the ones you need.

## Install on a new device

```bash
uv venv .runtime/langflow --python 3.12
uv pip install --python .runtime/langflow/Scripts/python.exe langflow==1.14.1
```
