# 05. Model pipeline

Status: in place. The live settings are in `config/models.yaml`, and `hive-model` explains the choices. Differences from this page: one local model, `qwen3.5:2b`, does text and images. NVIDIA was added. GLM is a main engine only. `hive-local` was replaced by `tools/models/ask.py`. Ollama models with "cloud" in their name are refused, because they leave the laptop. Model facts were checked on 1 January 2027. Sources are in [14](14-sources-and-open-questions.md).

## The idea

Use the cheapest tool that does the job well. Code is better than a small model for simple rules. A small model is enough for sorting. Claude is kept for planning, writing and hard judgement.

## Tiers

| Tier | What it is | Good for | Cost |
|---|---|---|---|
| T0 | Plain code | Rules, maths, duplicates, schedules | Free |
| T1 | Small local model | Labels, routing, short summaries, file names | Free |
| T2 | Local mixture-of-experts model | Longer summaries, extraction, first drafts, local critic | Free, slower |
| T3 | Free cloud model | Public web pages, second opinion | Free, with daily limits |
| T4 | Claude Haiku | Fast checks, bulk reading | Claude plan limit |
| T5 | Claude Sonnet | Planning, combining, writing | Claude plan limit |
| T6 | Claude Opus | Hard research, final critic, architecture | Claude plan limit, highest use |

## Pipeline

```mermaid
flowchart TB
    T["Task"] --> R0{"Can code do it?"}
    R0 -->|"yes"| T0["T0 code"]
    R0 -->|"no"| P{"Privacy class"}
    P -->|"secret"| STOP["Never sent to any model"]
    P -->|"private or work"| D1{"Difficulty"}
    P -->|"public"| D2{"Difficulty"}
    D1 -->|"easy"| T1["T1 local small"]
    D1 -->|"medium"| T2["T2 local MoE"]
    D1 -->|"hard"| CL["T4 to T6 Claude"]
    D2 -->|"easy"| T1
    D2 -->|"medium"| T3["T3 free cloud or T2"]
    D2 -->|"hard"| CL
    T1 --> CK{"Confident and valid?"}
    T2 --> CK
    T3 --> CK
    CK -->|"no"| UP["Move up one tier"]
    UP --> CL
    CK -->|"yes"| G["Quality gate"]
    CL --> G
    T0 --> G
```

## Local models for this laptop

Sizes come from the Ollama library. Whether each fits is my estimate from file size, because a model also needs working memory. We will test speed and quality on your laptop before choosing.

| Use | First choice | Size | Fits in 4 GB VRAM | Backup |
|---|---|---|---|---|
| Router and labels (T1) | `qwen3.5:2b` | 2.7 to 3.1 GB | Yes, tight | `qwen2.5:3b-instruct` (installed) |
| Tool calls (T1) | `granite4:3b` | 2.1 GB | Yes | `qwen3.5:2b` |
| Better small model (T1) | `qwen3.5:4b` | 3.3 to 4.0 GB | Borderline | `qwen3.5:2b` |
| Local MoE (T2) | `lfm2.5:8b` | 5.2 GB | Partly, the rest uses RAM | `qwen3.5:4b` |
| Images | `qwen3-vl:2b` | 1.9 GB | Yes (installed) | `qwen3.5:2b` |
| Embeddings | `bge-m3` | 1.2 GB | Runs on CPU, to keep the GPU free | `qwen3-embedding:0.6b` |
| Reranker | bge-reranker-v2-m3 through FlagEmbedding | To be measured | Runs on CPU | No reranking |
| Speech to text | faster-whisper, small model | To be measured | Yes | whisper.cpp |
| Text to speech | Kokoro-82M | To be measured | Runs on CPU | Piper |

Larger models such as `gpt-oss:20b` (14 GB) or `qwen3.6:35b` (23 GB) are not practical with 16 GB of RAM. `qwen4` is 36 GB or more.

## MoE: two meanings, both used

1. **Mixture-of-experts model.** Inside one model, only some parts work on each word. This makes a larger model faster. Locally, `lfm2.5:8b` is the realistic choice because its name indicates about 1B active parameters. In the free cloud, `gpt-oss-120b` is a mixture-of-experts model.
2. **Mixture of expert agents.** Several agents with different skills work on one question, and a gate decides which are needed. This is how R4 and P9 work. It matters more for quality than the model type does.

```mermaid
flowchart LR
    Q["Concept"] --> GT["Expert gate: which experts are needed?"]
    GT --> L["Legal"]
    GT --> F["Financial"]
    GT --> T["Technical"]
    GT --> M["Market"]
    GT --> X["Others on demand"]
    L --> W["Weighted combine"]
    F --> W
    T --> W
    M --> W
    X --> W
    W --> C["Critic and checks"]
```

## Free cloud models

These limits change often. The gateway reads the provider's response and slows down by itself.

| Provider | What was confirmed | Use here |
|---|---|---|
| OpenRouter free models | 20 requests a minute. 50 a day, or 1,000 a day after buying 10 credits. | Backup for public data |
| Groq free plan | A free plan exists. I could not confirm its exact limits. Groq says it does not keep request data by default. | First free choice, after you check limits in your account |
| Google Gemini free tier | Several Flash models are free. Google says free-tier content is used to improve its products. | Public data only |
| GitHub Models | Retired on 30 July 2026 | Not used |
| Cerebras | Only a $5 trial for 30 days, after adding a payment method | Not used |

Because you want no spending beyond Claude, the plan does not assume the OpenRouter credit purchase.

## Privacy classes

| Class | Examples | Allowed engines |
|---|---|---|
| `secret` | Passwords, tokens, bank logins, ID numbers | None. Blocked by code before any model call. |
| `private` | Email, finance, personal files, resume | Local and Claude. Codex only if you allow it. |
| `work` | Client documents, product plans, leads | Local. Claude or Codex only if your employer allows it. |
| `public` | News, papers, public web pages | All |

If a job mixes classes, the strictest one applies.

## Choosing the engine yourself

| You want | Do this |
|---|---|
| Claude does the main work | `hive claude` |
| GLM does the main work, public data only | `hive glm` |
| Codex does the main work | `hive codex`, `hive codex-glm` or `hive codex-local` |
| One helper for one job | Say "use nvidia", "use groq", "use gemini" or "use local" |
| One helper for all small jobs | Set `mode` in `config/models.yaml` |
| Automatic | Leave `mode: auto` |

Your choice never overrides the privacy rules.

## How Claude uses local models

Claude Code does not support routing itself to non-Claude models. Anthropic's gateway page says so. Changing its server address would also switch off Remote Control.

So the design does not change Claude Code. Instead, Claude runs the script `tools/models/ask.py`. It hands a simple task to Ollama or a free model, and Claude reads only the short result.

```mermaid
sequenceDiagram
    participant Claude as Claude Code
    participant MCP as hive-local MCP
    participant Ollama

    Claude->>MCP: local_run("label these 200 emails", schema)
    MCP->>Ollama: Small batches with a fixed format
    Ollama-->>MCP: Labels and confidence
    MCP->>MCP: Validate and retry bad rows
    MCP-->>Claude: Counts, and only the unsure rows
```

## Settings

```yaml
# config/models.yaml
tiers:
  T1: { engine: ollama, model: "qwen3.5:2b", fallback: "qwen2.5:3b-instruct" }
  T2: { engine: ollama, model: "lfm2.5:8b",  fallback: "qwen3.5:4b" }
  T3: { engine: openai_compatible, provider: groq, fallback: openrouter }
  T4: { engine: claude, model: haiku }
  T5: { engine: claude, model: sonnet }
  T6: { engine: claude, model: opus }
fallback_order: [claude, codex, local, free_cloud, queue]   # engines not allowed for the privacy class are skipped
codex_allowed_for: [public]                                 # add private here if you want it
local:
  max_loaded_models: 1
  keep_loaded_minutes: 5
```
