# 08. Skills, MCP servers and tools

Status: the open-source skills are copied into each module at a fixed version. Each module's `tools/tools.md` shows what is ready and what is not installed. I confirmed on 1 January 2027 that each repository and skill name below exists. I have not tested how good each skill is.

## Skill sources

| Short name | Repository | Licence | Plugin marketplace name |
|---|---|---|---|
| `ant` | [anthropics/skills](https://github.com/anthropics/skills) | No repository-wide licence shown. Check each skill. | `anthropic-agent-skills` |
| `kwp` | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Apache-2.0 | `knowledge-work-plugins` |
| `fin` | [anthropics/financial-services](https://github.com/anthropics/financial-services) | Apache-2.0 | `claude-for-financial-services` |
| `mkt` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | MIT | `marketingskills` |
| `sci` | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT | Copy the skill folder |
| `wsh` | [wshobson/agents](https://github.com/wshobson/agents) | MIT | `claude-code-workflows` |
| `ali` | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | MIT | `claude-code-skills` |
| `local` | Already on this laptop | Various | Installed |
| `hive` | Written by us for this project | Yours | In this repository |

## Skills for each module

Written as `source: skill`. The `hive` skill in each row is the custom one that ties the module together.

| Module | Open-source skills | Custom skill |
|---|---|---|
| P1 AI dashboard | `kwp: productivity/task-management`, `kwp: data/build-dashboard`, `wsh: kpi-dashboard-design`, `local: dataviz` | `hive-dashboard` |
| P2 Finance | `kwp: small-business/cash-flow-snapshot`, `kwp: finance/reconciliation`, `kwp: finance/variance-analysis`, `ant: xlsx`, `ant: pdf` | `hive-finance` |
| P3 Email | `kwp: small-business/inbox-manager`, `kwp: customer-support/draft-response`, `ali: inbox-triage`, `ali: inbox-setup` | `hive-email` |
| P4 Files | `ant: pdf`, `ant: docx`, `sci: markitdown` | `hive-files` |
| P5 Digest | `kwp: sales/daily-briefing`, `kwp: enterprise-search/digest`, `ali: pulse`, `local: anthropic-skills:morning` | `hive-digest` |
| P6 Content | `mkt: content-strategy`, `mkt: copywriting`, `mkt: copy-editing`, `mkt: social`, `mkt: video`, `mkt: seo-audit`, `mkt: ai-seo`, `kwp: marketing/draft-content`, `ali: video-content-strategist` | `hive-content` |
| P7 Hiring | `kwp: human-resources/interview-prep`, `kwp: human-resources/comp-analysis`, `ant: docx`, `ant: pdf` | `hive-jobs` |
| P8 Survey and interview | `kwp: design/user-research`, `kwp: design/research-synthesis`, `kwp: product-management/synthesize-research`, `mkt: customer-research`, `ali: interview-mapper`, `ali: ux-researcher-designer` | `hive-interview` |
| P9 Stocks | `fin: equity-research/idea-generation`, `fin: equity-research/earnings-analysis`, `fin: equity-research/thesis-tracker`, `fin: equity-research/catalyst-calendar`, `fin: financial-analysis/dcf-model`, `fin: financial-analysis/comps-analysis`, `wsh: backtesting-frameworks`, `wsh: risk-metrics-calculation`, `wsh: forecast-audit`, `local: india-trade-check` | `hive-stocks` |
| W1 Meetings | `kwp: sales/call-prep`, `kwp: sales/call-summary`, `kwp: legal/meeting-briefing`, `ali: meetings` | `hive-meeting` |
| W2 Leads | `kwp: sales/account-research`, `kwp: sales/lead-triage`, `kwp: sales/draft-outreach`, `kwp: sales/crm-hygiene-check`, `kwp: sales/handle-objection`, `mkt: prospecting`, `mkt: cold-email`, `mkt: pricing`, `ali: pricing-strategist` | `hive-leads` |
| W3 Decisions | `wsh: architecture-decision-records`, `wsh: signed-audit-trails-recipe`, `kwp: engineering/architecture`, `ali: decision-logger`, `ali: postmortem`, `ali: stress-test`, `ali: challenge` | `hive-decisions` |
| W4 Competitors | `kwp: sales/competitive-intelligence`, `kwp: marketing/competitive-brief`, `mkt: competitor-profiling`, `mkt: competitors`, `mkt: sales-enablement`, `ali: competitive-teardown`, `wsh: competitive-landscape` | `hive-competitors` |
| W5 Product to deployment | `kwp: engineering/deploy-checklist`, `kwp: operations/status-report`, `kwp: small-business/proposal-builder`, `kwp: sales/close-plan`, `mkt: launch`, `mkt: offers`, `ali: contract-and-proposal-writer` | `hive-deploy` |
| W6 Work research | `kwp: legal/review-contract`, `kwp: legal/compliance-check`, `kwp: legal/legal-risk-assessment`, `kwp: finance/financial-statements`, `kwp: engineering/system-design`, `ali: gdpr-dsgvo-expert`, `ali: eu-ai-act-specialist`, `ali: dossier`, `wsh: market-sizing-analysis` | `hive-work-research` |
| R1 Literature | `sci: literature-review`, `sci: paper-lookup`, `sci: citation-management`, `sci: scientific-critical-thinking`, `sci: peer-review`, `sci: pyzotero`, `ali: litreview`, `local: research-paper-expert` | `hive-literature` |
| R2 Deep web | `local: anthropic-skills:deep-research`, `kwp: enterprise-search/search-strategy`, `kwp: enterprise-search/knowledge-synthesis`, `sci: market-research-reports`, `ali: research`, `ali: dossier` | `hive-deep-web` |
| R3 Radar | `kwp: enterprise-search/digest`, `ali: pulse`, `ali: patent`, `sci: database-lookup` | `hive-radar` |
| R4 Concept | `sci: scientific-brainstorming`, `sci: hypothesis-generation`, `sci: what-if-oracle`, `sci: consciousness-council`, `wsh: before-you-build`, `ali: scenario-war-room` | `hive-concept` |
| All modules | `ant: skill-creator`, `ant: mcp-builder`, `wsh: llm-evaluation`, `wsh: rag-implementation`, `wsh: hybrid-search-implementation` | `hive-gate`, `hive-router` |

## MCP servers

An MCP server gives an engine a set of tools, such as "search mail".

### Ready-made

| Server | Licence | Used for | Modules | Needs from you |
|---|---|---|---|---|
| Gmail connector in Claude | Anthropic | Mail in Claude sessions | P3, P5 | Already connected |
| Google Calendar and Drive connectors | Anthropic | Calendar and files | P4, P5, W1 | You must authorize them |
| [google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp) | MIT | Mail, calendar and Drive when Claude is not the engine | P3, P4, P5, W1 | Your own Google OAuth app |
| [ms-365-mcp-server](https://github.com/Softeria/ms-365-mcp-server) | MIT | OneDrive, Outlook | P4, W1 | Microsoft sign-in |
| [playwright-mcp](https://github.com/microsoft/playwright-mcp) | Apache-2.0 | Pages that need a browser | R2, R3, W4 | Already available |
| [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Check | Testing web pages | W5, P6 | Already available |
| [mcp-searxng](https://github.com/ihor-sokoliuk/mcp-searxng) | MIT | Free web search through your own SearXNG | R1 to R4, W2, W4, W6, P5, P6, P7 | SearXNG running locally |
| [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | Apache-2.0 | Papers on arXiv | R1, R3 | Nothing |
| [paper-search-mcp](https://github.com/openags/paper-search-mcp) | MIT | arXiv, PubMed, bioRxiv and more | R1, R3 | Nothing for basic use |
| [github-mcp-server](https://github.com/github/github-mcp-server) | MIT | Issues, releases, repositories | W3, W5, R3 | GitHub sign-in (already done for `gh`) |
| [kite-mcp-server](https://github.com/zerodha/kite-mcp-server) | MIT | Zerodha portfolio | P9 | Zerodha account. Order tools stay off. |
| NSE India connector in Claude | Third party | Indian market history | P9 | Already connected. Claude sessions only, so other engines need another price source. |
| Hugging Face connector in Claude | Hugging Face | Models and papers | R1, R3, P5 | Already connected |
| Canva connector in Claude | Canva | Design export | P6 | Already connected. Some features may need a paid plan. |

### Custom servers: replaced by scripts

The servers below were part of the older service design and were **not** made. Small scripts in `tools/` do the needed parts, and they work in both engines.

Some names, such as `hive-jobs`, are both a skill and a server on purpose. The skill tells the agent how to work, and the server gives it the tools.

| Server | Tools it gives | Why it is needed |
|---|---|---|
| `hive-core` | `job_create`, `job_status`, `approval_list`, `module_list` | One door for Claude Code, Codex and the console |
| `hive-local` | `local_run`, `local_embed`, `local_transcribe`, `local_vision` | Lets Claude give simple work to local models |
| `hive-rag` | `rag_search`, `rag_add`, `rag_sources`, `rag_delete` | Separate memories with access rules |
| `hive-gate` | `gate_validate`, `gate_verify`, `gate_citations`, `gate_critic` | The shared checkers |
| `hive-files` | `scan`, `plan_moves`, `apply_plan`, `undo` | File changes that can always be undone |
| `hive-finance` | `import_statement`, `list_renewals`, `net_worth` | Money facts stay in tables, not in prompts |
| `hive-jobs` | `boards_search`, `score_fit`, `track_application` | Official job-board APIs only |
| `hive-radar` | `watch_add`, `watch_run`, `changes_since` | One watcher for all modules |

Claude can call these servers only after you allow them. Tools that send, delete or spend are never on the "always allow" list.

## Open-source tools

| Need | Choice | Licence | Notes |
|---|---|---|---|
| Web search | [SearXNG](https://github.com/searxng/searxng) | AGPL-3.0 | Runs locally, no key |
| Page reading | [Crawl4AI](https://github.com/unclecode/crawl4ai) | Apache-2.0 | Use the library, not its cloud |
| Document conversion | [Docling](https://github.com/docling-project/docling) | MIT | PDF, Word, slides |
| Page change tracking | [changedetection.io](https://github.com/dgtlmoon/changedetection.io) | Apache-2.0 | For R3 and W4 |
| Feeds | [Miniflux](https://github.com/miniflux/v2) or our own reader | Apache-2.0 | Our own reader uses less RAM |
| Extra feeds | [RSSHub](https://github.com/DIYgod/RSSHub) | AGPL-3.0 | Optional |
| Claude usage | [ccusage](https://github.com/ccusage/ccusage) | MIT | Reads local Claude Code logs |
| Budget ledger | [Actual Budget](https://github.com/actualbudget/actual) | MIT | Local first |
| Subscriptions | [Wallos](https://github.com/ellite/Wallos) | GPL-3.0 | Optional. Our own table may be enough. |
| File type check | [Magika](https://github.com/google/magika) | Apache-2.0 | Finds files with a false extension |
| Malware scan | Windows Defender, then [ClamAV](https://github.com/Cisco-Talos/clamav) and [YARA-X](https://github.com/VirusTotal/yara-x) | Built in, GPL-2.0, BSD-3-Clause | Defender first |
| Duplicates | [Czkawka](https://github.com/qarmin/czkawka) | Mixed, check | Files and similar images |
| File rules | [organize](https://github.com/tfeldmann/organize) | MIT | Rule ideas and simple cases |
| Cloud storage | [rclone](https://github.com/rclone/rclone) | MIT | OneDrive and Google Drive |
| Speech to text | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | Local |
| Meeting notes | [Meetily](https://github.com/Zackriya-Solutions/meetily) | MIT | Local recording and transcripts |
| Text to speech | [Kokoro](https://github.com/hexgrad/kokoro) | Apache-2.0 | Local voice |
| Motion graphics | [HyperFrames](https://github.com/heygen-com/hyperframes) | Apache-2.0 | HTML to video |
| Job search | [career-ops](https://github.com/career-ops-hq/career-ops) | MIT | Ideas and job map. Review before use. |
| Resume | [Reactive Resume](https://github.com/reactive-resume/reactive-resume) | MIT | Optional |
| Persona simulation | [TinyTroupe](https://github.com/microsoft/TinyTroupe) | MIT | For P8 |
| Stock research | [TradingAgents](https://github.com/TauricResearch/TradingAgents) | Apache-2.0 | Debate pattern for P9 |
| Market data | [yfinance](https://github.com/ranaroussi/yfinance) | Apache-2.0 | Unofficial source, can break |
| CRM | SQLite table first, [Twenty](https://github.com/twentyhq/twenty) later | Mixed, check | Twenty needs more RAM |
| Publishing | [Postiz](https://github.com/gitroomhq/postiz-app) | AGPL-3.0 | Optional, heavier |
| Secrets in Git | [Gitleaks](https://github.com/gitleaks/gitleaks) | MIT | Blocks accidental commits |

## Tools I chose not to use

| Tool | Reason |
|---|---|
| n8n | Useful, but it repeats what `hive-core` does and uses more RAM. Its licence is not fully open source. |
| JobSpy | It scrapes LinkedIn and other sites. LinkedIn forbids that. |
| vectorbt | Its licence adds a limit on selling. We can start with simpler backtests. |
| Remotion | Good, but it has its own licence terms. HyperFrames is Apache-2.0. |
| Piper (old repository) | Archived. The new version is GPL-3.0 and stays as a backup. |
| Maybe Finance | Archived. |
| Large "swarm" frameworks such as Ruflo | They add many agents and tokens. Your limit is the scarce resource. |

## How a skill gets installed safely

A skill can contain scripts that run on your laptop, so it gets checked like any other software.

```mermaid
flowchart LR
    A["Pick skill"] --> B["Download one fixed version"]
    B --> C["Read SKILL.md and scripts"]
    C --> D["Scan for secrets and risky commands"]
    D --> E["Copy only the needed skill"]
    E --> F["Try it on a sample task"]
    F --> G["Record name, version and licence"]
```

We install only the skills in the table above, not whole collections. Each skill's description uses a little context in every session, so fewer is better.

Commands that will be used after you approve, shown for reference:

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install sales@knowledge-work-plugins
claude plugin install legal@knowledge-work-plugins
```
