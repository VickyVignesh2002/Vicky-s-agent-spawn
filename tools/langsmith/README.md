# LangSmith

LangSmith shows every agent step, tool call and token count. Use it to find out why a result was wrong.

| Question | Answer |
|---|---|
| Installed? | Yes, the official Claude Code plugin, for this project only |
| On or off? | Off. It turns on only for a session started with `--trace`. |
| Start with tracing | `hive claude --trace` |
| Free plan | 5,000 traces a month, kept for 14 days |
| Key | Add a tracing key with `hive inputs` |

## Before you turn it on

With tracing on, your messages, tool inputs and tool outputs are uploaded to LangSmith. It removes common secrets, but its makers say this is not a guarantee. Use it only for public work, such as R1, R2 and R3. Never use it with mail, money or company files.

`/langsmith-tracing:mute` hides the content of the current conversation.

## Codex

Install the plugin once Codex is on this laptop:

```bash
codex plugin marketplace add langchain-ai/langsmith-codex-plugins
codex plugin add tracing@langsmith-codex-plugins
```

Then run `/hooks` inside Codex to trust it, and start with `hive codex --trace`.
