# How every Hive task runs

The main session follows these steps. Claude Code and Codex use the same ones.

1. **Load.** Read the module's `MODULE.md` and `config.yaml`, then the one task file that fits. Read `config/profile.local.yaml` if it exists. Do not load other modules.
2. **Check what is missing.** If a needed input is absent, ask one short question, or use the default in the task and say so.
3. **Set the privacy class.** Use the module's class, or a stricter one. For `work`: unless `employer_allows_claude` is `Yes` in the profile, do not open client or company documents in this session. Use public data, or send the text to a local model with `tools/models/ask.py --privacy work --in <file>`, which prints only the answer.
4. **Choose the model.** Use code first. For small, repeated jobs use `tools/models/ask.py`. Use subagents for thinking work. If the user named a provider, pass `--provider`. See `config/models.yaml`.
5. **Plan.** For three steps or more, start `hive-planner`. For a small task, follow the task file directly.
6. **Work.** Start the worker type named in each role file. Put this in its prompt: the role file path, the exact inputs, the output format and the limit. Run at most three at once, and only when the steps do not depend on each other.
7. **Gate.** Run the level in the task file:
   - `G0`: `hive-validator` only, or the script that did the work
   - `G1`: `hive-validator`, then a short critique with a local model when the text allows it
   - `G2`: `hive-validator`, `hive-citation-checker`, `hive-verifier`, `hive-critic`, in that order
   - `G3`: as G2, then a second critic on another model if one is allowed, and the user's approval
   Fix real problems, two rounds at most. After that, show what is still unverified.
8. **Ask before acting.** `A0` and `A1` may run. For `A2` and `A3`, show the exact final text, recipient, file list or amount, and wait for a clear yes to that exact action. A changed action needs a new yes.
9. **Save.** Write results to `workspace/<module id>/`. Save useful, checked material to the module's memory with `tools/rag/rag.py`.
10. **Report.** Give the answer first, then sources, doubts, and which models did the work. Say clearly if a fallback was used.

## If the main engine reaches its limit

Save progress in `workspace/<module id>/handoff.md`: goal, done, next step, open files. Then tell the user to continue with `hive glm`, `hive codex` or `hive codex-local`. The new session reads that file first. GLM sessions are for public and non-sensitive work only.

## In Codex

Custom agents carry the same instructions, but Codex does not enforce their tool limits. Treat the limits as rules. Use `codex --sandbox workspace-write` and keep approval prompts on.
