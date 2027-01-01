# 09. How to configure anything

Status: in place. There is no settings screen. You edit a small text file, or ask in plain words.

## Two ways to change a setting

| Way | Example |
|---|---|
| Plain words, in Claude Code or Codex | "Set the morning digest to 3 minutes and block crypto news" |
| Edit a file | Open `modules/personal/05-morning-digest/config.yaml` |

Both change the same file. Commit the change in Git if you want to be able to go back.

## The files

| File | Controls |
|---|---|
| `modules/<group>/<module>/config.yaml` | One module: check level, topics, folders, limits |
| `config/models.yaml` | Engines, helper models and the order to try them |
| `config/rag.yaml` | Which module may read which memory |
| `config/profile.local.yaml` | Your answers from `hive inputs`. Not in Git. |
| Windows Credential Manager | Keys. Never in a file. |

## Which setting wins

```mermaid
flowchart LR
    A["Module config.yaml"] --> B["What you ask for in this request"]
    B --> C["Safety rules in AGENTS.md always win"]
```

## Common changes

| You want | Change |
|---|---|
| Use one helper for everything | `mode: nvidia` in `config/models.yaml`, or `auto` to go back |
| Use one helper once | Say "use groq for this" |
| Stricter checking | `gate: G3` in the module's `config.yaml` |
| Pause a module | `enabled: false` in the module's `config.yaml` |
| Share a memory with another module | Add the module to `readers` in `config/rag.yaml` |
| Use another local model | Change `models` under `local` in `config/models.yaml` |
| Add a news source | `sources: add` in the P5 `config.yaml` |
| Change how a specialist works | Edit its file in `modules/<group>/<module>/agents/` |
| Change your answers or keys | Run `hive inputs` again |

After you change `agents/` or a `MODULE.md`, run these two commands. The first updates the copies that Claude Code and Codex read. The second looks for mistakes.

```text
uv run python tools/build/sync.py
uv run python tools/build/check.py
```

## Adding a new module later

1. Copy the closest module folder and give it a new name.
2. Change its `MODULE.md`, `config.yaml`, roles and tasks.
3. Add its memory to `config/rag.yaml`, and a row to the table in `AGENTS.md`.
4. Run the two commands above.

You can also ask Claude Code to do all four steps.
