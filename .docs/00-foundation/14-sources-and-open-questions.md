# 14. Sources and open questions

Facts were checked on 1 January 2027. Prices, limits and rules change, so they will be checked again before each phase.

## Answered on 1 January 2027

| Question | Answer |
|---|---|
| Last day of the GLM plan | 27 March 2027 |
| Grok or Groq? | Groq, for its free API key. Grok (xAI) was removed. |
| Claude plan | Pro |
| GitHub repository | This one |
| Company data in Claude | Your answer is in `config/profile.local.yaml`, which Git ignores |

## Questions still open

Answer these in `input.html` (run `hive inputs`), or in chat. Never put keys in chat. Your answers stay on your laptop.

| Question | What I assume until you answer |
|---|---|
| "Hacoon": do you mean HOCON? | Yes. See [15](15-formats-and-tools-decisions.md). |
| May private data go to GLM? I found no data policy on the pages I read. | No |
| Do you have a ChatGPT plan for Codex? | No |
| Terms for the hiring, leads, finance and stock modules | Empty |
| Is "Work Researcher" right for "Lear researcher"? | Yes |

## Facts I could not confirm

- Whether the Codex CLI is included in the free ChatGPT plan
- Groq's current free limits for each model
- Whether Anthropic has a stated position on a private tool that only its owner uses
- Real speed of the suggested local models on this laptop
- Whether Zerodha's hosted MCP server is free of charge
- The exact order-rate limit in the NSE documents, because that file did not load
- Country coverage and limits of the Adzuna job API
- NVIDIA's trial limits and terms
- Exact Gemini model names for the free tier. Check `config/models.yaml` after you add a key.
- If ordinary uploads through Telegram Drive can lead to a ban
- Which free sources to use for retraction, patent and clinical-trial checks. They will be chosen when R1 and R3 are built.
- Quality of the open-source skills. I checked that they exist, not how well they work.

## Sources

### Claude and Codex

- [Use the Claude Agent SDK with your Claude plan](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), updated 30 October 2026
- [Claude Code legal and compliance](https://code.claude.com/docs/en/legal-and-compliance)
- [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)
- [Remote Control](https://code.claude.com/docs/en/remote-control)
- [LLM gateway](https://code.claude.com/docs/en/llm-gateway)
- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Usage monitoring](https://code.claude.com/docs/en/monitoring-usage)
- [Codex pricing](https://learn.chatgpt.com/docs/pricing.md)
- [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)

### Models

- Ollama library: [qwen3.5](https://ollama.com/library/qwen3.5), [lfm2.5](https://ollama.com/library/lfm2.5), [granite4](https://ollama.com/library/granite4), [qwen3-vl](https://ollama.com/library/qwen3-vl), [gpt-oss](https://ollama.com/library/gpt-oss), [qwen4](https://ollama.com/library/qwen4), [bge-m3](https://ollama.com/library/bge-m3), [qwen3-embedding](https://ollama.com/library/qwen3-embedding)
- [Groq rate limits](https://console.groq.com/docs/rate-limits) and [data policy](https://console.groq.com/docs/your-data)
- [OpenRouter limits](https://openrouter.ai/docs/api-reference/limits)
- [Gemini pricing and data use](https://ai.google.dev/gemini-api/docs/pricing)
- [GitHub Models retirement notice](https://docs.github.com/en/github-models/use-github-models/prototyping-with-ai-models)
- [Cerebras limits](https://inference-docs.cerebras.ai/support/rate-limits)

### Added on 1 January 2027

- Z.ai: [usage policy](https://docs.z.ai/devpack/usage-policy), [Claude Code setup](https://docs.z.ai/devpack/tool/claude), [Codex setup](https://docs.z.ai/devpack/tool/codex), [plans and credits](https://docs.z.ai/devpack/overview)
- LangSmith: [Claude Code tracing](https://docs.langchain.com/langsmith/trace-claude-code.md), [pricing](https://www.langchain.com/pricing)
- Langflow: [installation](https://docs.langflow.org/get-started-installation), [security advisories](https://github.com/langflow-ai/langflow/security/advisories)
- Telegram: [api_id rules](https://core.telegram.org/api/obtaining_api_id), [Telegram Drive source](https://github.com/caamer20/Telegram-Drive)
- Formats: [Neuro SAN](https://github.com/cognizant-ai-lab/neuro-san), [TOON](https://github.com/toon-format/toon), [Claude Code skills](https://code.claude.com/docs/en/skills), [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

### Rules of other services

- [LinkedIn User Agreement](https://www.linkedin.com/legal/user-agreement) and [prohibited software](https://www.linkedin.com/help/linkedin/answer/a1341387)
- [Telegram API terms](https://core.telegram.org/api/terms)
- [Greenhouse job board API](https://docs.greenhouse.io/job-board.html), [Lever postings API](https://github.com/lever/postings-api), [Ashby job postings API](https://developers.ashbyhq.com/docs/public-job-posting-api), [Adzuna](https://developer.adzuna.com/)

### Stock trading in India

- [Zerodha on retail algo rules](https://zerodha.com/z-connect/business-updates/explaining-the-latest-sebi-algo-trading-regulations)
- [Fyers on rules from 1 April 2026](https://support.fyers.in/portal/en/kb/articles/what-are-the-new-sebi-rules-for-retail-algo-trading-from-april-01-2026)
- [Angel One on the November 2026 static IP circular](https://www.angelone.in/news/market-updates/nse-limits-static-ip-access-in-retail-algo-trading-sets-penalties-for-brokers), a secondary source
- [Zerodha: trading limits for NRIs](https://support.zerodha.com/category/account-opening/nri-account-opening/trading/articles/segments-in-which-nris-are-allowed-to-trade)
- [Kite Connect plans](https://zerodha.com/products/api/) and [Kite MCP server](https://github.com/zerodha/kite-mcp-server)
