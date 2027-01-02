# 15. Decisions on formats and added tools

Date: 1 January 2027.

## HOCON agent files: not used

You wrote "hacoon". I read that as **HOCON**, the format used by [Neuro SAN](https://github.com/cognizant-ai-lab/neuro-san) for agent networks. Please tell me if you meant something else.

| Question | Answer |
|---|---|
| What is good about it? | One file can describe a whole agent network, with comments and shared values |
| What does it need? | The Neuro SAN Python runtime, and a model API key for its examples |
| Can Claude Code or Codex read it? | I found no sign that they can. Claude Code documents Markdown agents, and Codex documents TOML agents. |
| Benefit for you | None now. It would add a second runtime, which you said you do not want. |

**Decision:** Markdown is the source, and a script makes the Codex TOML files. If you later want to run agents as a server, the role files can be converted.

## TOON: not used

[TOON](https://github.com/toon-format/toon) is a compact way to write JSON data for models. Its own tests show about 43% fewer tokens than JSON. But it also says CSV is smaller for plain tables, and that deeply nested data often works better as compact JSON.

**Decision:** use CSV for tables and Markdown for text. This gives most of the saving and needs no new tool.

## GLM coding plan: a main engine, not a helper

[Z.ai's policy](https://docs.z.ai/devpack/usage-policy) says the plan "may only be used within officially supported tools and products". Claude Code, Codex and ZCode are on its list. A script of ours is not. So GLM starts through `hive glm` or `hive codex-glm`, and the selector refuses to call it directly. Breaking the rule could get the account limited or banned.

Anthropic says it does not support running Claude Code with other companies' models. It works according to Z.ai, but Anthropic will not help with problems there.

Good timing for GLM: Z.ai charges half outside Monday to Friday, 14:00 to 18:00 in UTC+8. GLM-5.3-Flash also has a half-price offer until 31 January 2027.

## LangSmith: installed, off by default

It uploads messages and tool output, so it stays off until you start a session with `--trace`. See `tools/langsmith/README.md`.

## Langflow: installed, optional

It is a canvas for drawing flows. The agents do not need it. It answers only on this laptop and asks for a login. See `tools/langflow/README.md`.

## Telegram Drive: yes, with limits

It is open source and uses your own Telegram account. Agents prepare files for it, and you upload them. Telegram Desktop's cache holds only 0.57 GB, so moving it is not worth the risk. See `modules/personal/04-file-organizer/tools/telegram-drive.md`.

## Drive D: backup and archive only

D is a USB drive. Earlier pages suggested it for live data, which was wrong, because agents would fail when it is unplugged. Live data stays in this folder on V.

## Open-source skills: copied at a fixed version

They sit inside each module and are read only when needed, so they use no context before that. A scan looked for hidden code, downloads, deletion and attempts to skip approval. Its seven notes were harmless examples. I did not read every line of every skill.
