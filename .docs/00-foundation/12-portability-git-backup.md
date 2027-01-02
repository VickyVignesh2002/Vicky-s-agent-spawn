# 12. Moving devices, Git and backup

Status: Git and portable folders are in place. Backup is manual for now: nothing copies your data by itself.

## The idea

Code, settings and data are kept apart. Code and settings go in Git. Data goes in one folder. Secrets go in the system's password store. Moving means bringing those three things to the new device.

```mermaid
flowchart LR
    subgraph Old["This laptop"]
        G1["Code and settings"]
        D1["Data folder"]
        S1["Keys"]
    end
    subgraph New["New device"]
        G2["git clone"]
        D2["Restore encrypted backup"]
        S2["Sign in again"]
        DR["hive status shows what is missing"]
    end
    G1 -->|"private GitHub repository"| G2
    D1 -->|"encrypted backup"| D2
    S1 -.->|"never copied in plain form"| S2
    G2 --> DR
    D2 --> DR
    S2 --> DR
```

## What goes where

| Kind | Place | In Git? |
|---|---|---|
| Code, prompts, skills, documents | This folder | Yes |
| Settings without secrets | `config/` | Yes |
| Memory and reports | `workspace/` in this folder | No |
| Local models | `J:\LLMs`, your Ollama folder | No, downloaded again |
| Keys and tokens | Windows Credential Manager | Never |

D has the most space, but it is a USB drive. Use it for backups and archives only.

## Rules that keep it portable

1. No fixed paths in code. Everything starts from this folder.
2. Python packages are locked with `uv`, and web packages with the npm lock file.
3. Databases are ordinary files: SQLite.
4. Windows-only parts, such as notices and start-up, sit behind a small adapter.
5. Docker is optional. The core runs without it.
6. Models are chosen by hardware profile, so a stronger device uses larger models without code changes.

On a stronger laptop, change the `local` models in `config/models.yaml`. On a weaker one, use `qwen3.5:0.8b`.

## Git plan

| Topic | Choice |
|---|---|
| Repository | One GitHub repository. Personal facts stay out of it, in `config/profile.local.yaml` and `workspace/`. |
| Main branch | `main` always works |
| New work | One branch per feature, then a pull request |
| Commit style | `feat:`, `fix:`, `docs:` |
| Protection | Run the tests and search for keys before each push. Gitleaks is not installed yet. |
| Versions | A tag after each phase, such as `v0.1-core` |

Documents, settings, prompts and agent definitions are all in Git, so you can see who changed what and return to an older version.

## Backup

Code and settings are safe once they are on GitHub. These two are not in Git, so copy them yourself, for example every week:

- `workspace/`, which holds results and memory
- `config/profile.local.yaml`, which holds your answers

Use an encrypted folder, because they can hold private data. Try restoring a copy once, so you know it works.

V and J are on one internal disk, so a copy on J does not protect V. D is a separate USB disk, so it is a good place for the backup.

## Moving to a new device

1. Install Git, Python, Node, Ollama and Claude Code.
2. Clone the repository.
3. Run `uv sync`, then download the two local models named in the main `README.md`.
4. Copy your backup of `workspace/` and `config/profile.local.yaml` into the folder.
5. Sign in to Claude, Google and the other services again.
6. Run `hive inputs` to add your keys again, then `hive status` to see what is missing.

## Other systems

| Target | Works? | Notes |
|---|---|---|
| Another Windows laptop | Yes | Same steps |
| Linux or Mac | Planned | Different adapters for notices and start-up |
| Small home server | Yes | Good later choice, because it stays on |
| Phone | Access only | Through Claude Remote Control |
