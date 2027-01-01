# P9. Stock Research and Paper Trading: architecture

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/09-stock-research](../../../modules/personal/09-stock-research/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Back to the [simple overview](README.md). Shared parts are explained in [swarm orchestration](../../00-foundation/03-swarm-orchestration.md), [model pipeline](../../00-foundation/05-model-pipeline.md) and [security](../../00-foundation/10-security-privacy-approvals.md).

## Agent team

Pattern: fan-out for research, then debate, then code-only risk rules. The debate idea follows the public [TradingAgents](https://github.com/TauricResearch/TradingAgents) project.

| Agent | Job | Tier | Tools | Cannot do |
|---|---|---|---|---|
| Research manager (planner) | Chooses experts, data and budget | T5 | `rag_search` | Set position size |
| Data keeper | Loads prices, checks dates, splits and gaps | T0 | NSE connector, yfinance | Fill gaps by guessing |
| Market analyst | Describes trend, breadth and sector strength | T0, T4 | Price tables | Predict an exact price |
| Market chooser | Compares markets for your situation | T5 | Research, your settings | Give tax advice |
| Filings reader | Extracts facts from results and filings | T2, T4 | Docling, `rag_search` | Use tools that write or send |
| Alternative data reader | Studies public job posts, launches and news | T2 or T3 | `hive-radar`, SearXNG | Use private or leaked data |
| Event analyst | Tracks results, dividends, splits and policy dates | T0, T5 | Event calendar | Assume an event result |
| Bull, bear and persona agents | Argue from fixed viewpoints with evidence | T5 | Evidence pack only | Add facts without sources |
| Judge | Weighs the debate and gives a view | T6 | Debate record | Ignore the risk result |
| Validator of ideas | Runs past tests and stress tests | T0 | Backtest code | Change rules after seeing results |
| Portfolio builder | Calculates size and overlap | T0 | Holdings table | Pass a limit |
| Risk officer | Blocks unsafe proposals | T0 | Limits in code | Be overruled by a model |
| Paper trader | Records pretend fills with costs | T0 | `p9_paper_trades` | Reach a broker |
| Scorekeeper | Compares forecasts with results | T0 | Price tables | Delete bad forecasts |
| Shared checkers | Check claims and logic | Mixed | `hive-gate` | Trade |

## Flow

```mermaid
flowchart TB
    Q["Question, schedule or event"] --> DK["Data keeper checks dates and gaps"]
    DK -->|"data not good enough"| NO["Stop and say why"]
    DK --> M["Market analyst"]
    DK --> F["Filings reader"]
    DK --> A["Alternative data reader"]
    DK --> E["Event analyst"]
    M --> EV["Evidence pack with source IDs"]
    F --> EV
    A --> EV
    E --> EV
    EV --> BU["Bull case"]
    EV --> BE["Bear case"]
    EV --> PE["Persona views"]
    BU --> J["Judge"]
    BE --> J
    PE --> J
    J --> T["Past test, if the idea has clear rules"]
    T --> PB["Portfolio builder"]
    PB --> R{"Risk limits in code"}
    R -->|"blocked"| NO
    R -->|"passed"| G["Quality gate G3"]
    G --> S["Suggestor: study, wait or avoid"]
    S --> Y{"You decide"}
    Y -->|"paper"| PT["Paper trade"]
    Y -->|"copy"| TK["Ticket for you to enter by hand"]
    Y -->|"no"| LOG["Save the reason"]
    PT --> SC["Score later"]
    LOG --> SC
```

## Sequence

Scenario: a company publishes results and an event proposal is prepared.

```mermaid
sequenceDiagram
    actor You
    participant R as Radar R3
    participant M as Research manager
    participant D as Data keeper
    participant X as Specialists
    participant B as Bull and bear
    participant J as Judge
    participant K as Risk code
    participant G as Quality gate
    participant P as Paper account

    R->>M: New results for a watched company
    M->>D: Prices and filings up to this time
    D-->>M: Clean data with dates
    M->>X: Read filing, event and sector
    X-->>M: Facts with source IDs
    M->>B: Same evidence for both sides
    B->>B: Two rounds at most
    B->>J: Cases and answers
    J->>K: View, confidence and proposed size
    alt A limit is broken
        K-->>You: Blocked, with the exact limit
    else Limits are met
        K->>G: Proposal
        G-->>You: For, against, wrong if, size and sources
        You->>P: Approve a paper trade
        P->>P: Next available price plus costs
        P-->>You: Recorded as paper
    end
```

## Model pipeline

```mermaid
flowchart LR
    A["Prices and ratios"] --> B["T0 calculations"]
    C["Public filings and news"] --> D["T2 local or T3 free cloud: extract"]
    D --> E["T4 Haiku: check difficult parts"]
    B --> F["Evidence pack"]
    E --> F
    F --> G["T5 Sonnet: bull, bear, personas"]
    G --> H["T6 Opus: judge"]
    H --> I["T0 size and risk"]
    I --> J["Critic on another model"]
```

| Step | First choice | Fallback | Note |
|---|---|---|---|
| Prices, ratios, tests | Code | Saved data, marked with its age | A model never does the arithmetic |
| Filing extraction | T2 local | T3 for public files, then T4 | Numbers are checked against the original table |
| Debate | T5 Sonnet | Codex, with public evidence only | No local-only final view |
| Judge | T6 Opus | T5 Sonnet, with lower confidence | If neither is available, no proposal is made |
| Size and limits | Code | None | Always runs |
| Market summary | T4 Haiku | T2 local | G1 level |

Your holdings, income and goals are `private`. They are used only by code, local models and Claude. Debate agents on a free cloud model would see public company data only.

## RAG

Collection: `p9`, privacy `private`. P5 receives small facts only, such as "results due on Tuesday".

```mermaid
flowchart LR
    FI["Filings and results"] --> IN["Ingest with publish time"]
    NW["News and public data"] --> IN
    TH["Your past ideas and reviews"] --> IN
    IN --> P9[("p9")]
    R3[("r3 events and changes")] --> TF["Time filter"]
    KN[("shared/knowledge")] --> TF
    P9 --> TF
    TF --> RE["Meaning and keyword search"]
    RE --> EP["Evidence pack"]
    PX[("Price tables in SQLite")] --> EP
```

| Field | Purpose |
|---|---|
| `symbol`, `market`, `sector` | Filters |
| `published_at` | When the public could first know it |
| `period` | The quarter or year described |
| `kind` | filing, news, event, thesis, review |
| `source_url`, `trust` | Evidence quality |
| `expires_at` | News 90 days. Filings and your reviews are kept. |

The **time filter** is essential. When the system studies a past date, it may read only what was public on that date.

## Data tables

| Table | Key fields |
|---|---|
| `p9_prices` | `symbol`, `date`, `open`, `high`, `low`, `close`, `volume`, `source` |
| `p9_events` | `symbol`, `type`, `date`, `status`, `source_url` |
| `p9_ideas` | `id`, `symbol`, `view`, `confidence`, `reason`, `wrong_if`, `review_on` |
| `p9_debates` | `idea_id`, `persona`, `claim`, `source_id`, `reply` |
| `p9_tests` | `idea_id`, `rules_hash`, `period`, `costs`, `result`, `tries` |
| `p9_paper_trades` | `idea_id`, `side`, `quantity`, `price`, `costs`, `time` |
| `p9_limits` | `name`, `value`, `changed_by`, `changed_at` |
| `p9_scores` | `idea_id`, `horizon`, `result`, `score` |

## Checks

Default level: G3. Market summaries use G1.

| Checker | What it looks for here |
|---|---|
| Validator | Data date, currency, units, split adjustment, totals, limits, and a filled "wrong if" field |
| Verifier | Every company fact matches a filing or named source |
| Citation checker | The source was public before the decision time |
| Critic | Herd thinking, a story fitted to the price, missing bear case, and overconfidence |

### Past tests: common traps

| Trap | What it means | Protection |
|---|---|---|
| Look-ahead | Using facts that were not known yet | Time filter and next-day prices |
| Survivorship | Testing only companies that still exist | Warn if the list lacks failed or removed companies |
| Too many tries | One of many random rules looks good | Count every try, and show the count |
| Missing costs | Ignoring tax, fees and price movement | Costs are required. Zero is not accepted. |
| One good period | Works only in one kind of market | Separate test periods, including bad markets |
| Model memory | The model may already know what happened later | Trust forward paper results more than past AI tests |

The last trap has no full fix. A language model may remember the history that it is asked to "predict". This is why paper trading forward in time matters most.

### Prediction score

Each idea stores a chance, a time frame and a clear result, such as "70% likely to beat NIFTY 50 in 6 months". When the time ends, the Scorekeeper compares it with the real result using a Brier score, where lower is better. The page shows if "70% likely" ideas are right about 70% of the time. It also shows results against the index. Fewer than 30 finished forecasts are marked as too few to judge.

### Risk rules in code

1. Limits come from `p9.yaml`, and agents cannot edit that file.
2. Position size uses pretend capital only.
3. New paper positions pause after the loss limit is reached.
4. Old or missing data blocks a proposal.
5. Futures, options, short selling and borrowed money are off.
6. The output list allows only `study`, `wait`, `avoid`, `paper_trade` and `copy_ticket`.

## MCP servers, skills and tools

Sources and licences are in the [catalog](../../00-foundation/08-skills-mcp-tools-catalog.md).

| Type | Name | Used by | Purpose |
|---|---|---|---|
| Skill | `fin: equity-research/idea-generation` | Research manager | Company ideas |
| Skill | `fin: equity-research/earnings-analysis` | Filings reader | Results |
| Skill | `fin: equity-research/thesis-tracker`, `fin: equity-research/catalyst-calendar` | Event analyst, scorekeeper | Reasons and dates |
| Skill | `fin: financial-analysis/dcf-model`, `fin: financial-analysis/comps-analysis` | Value persona | Valuation |
| Skill | `wsh: backtesting-frameworks` | Validator of ideas | Past tests |
| Skill | `wsh: risk-metrics-calculation`, `wsh: forecast-audit` | Risk officer, scorekeeper | Risk and forecast quality |
| Skill | `local: india-trade-check` | Suggestor | NSE and BSE review |
| Custom skill | `hive-stocks` | All | Starts the module |
| MCP | NSE India connector | Data keeper, market analyst | Past Indian prices, in Claude sessions |
| MCP | `kite-mcp-server` | Portfolio builder | Optional holdings view, with order tools removed |
| MCP | `mcp-searxng`, `hive-radar` | Readers, event analyst | Public news and changes |
| MCP | `hive-rag`, `hive-gate`, `hive-local`, `hive-core` | All | Memory, checks, local models, jobs |
| Tool | yfinance | Data keeper | Other markets, unofficial source |
| Tool | Docling | Filings reader | PDF tables |
| Custom tool | `risk_guard` | Risk officer | Hard limits |
| Custom tool | `paper_broker` | Paper trader | Pretend fills. It has no network access. |

If Kite is added later, we would host the server ourselves. Its README describes an `EXCLUDED_TOOLS` setting for creating read-only instances. The order, GTT and alert-changing tools would all be excluded, and the tool list checked at each start.

## Actions and approvals

| Action | Level | Undo |
|---|---|---|
| Read data, study, test | A0 | Not needed |
| Add to watchlist, save an idea | A1 | Remove |
| Record a paper trade | A1, after you choose it | Add a correcting entry |
| Show a ticket to copy | A0 | Not needed. Nothing is sent. |
| Change a risk limit | A3 | Return to the older value |
| Place a real order | Not available | You do this in your broker's app |

The ticket shows the symbol, side, quantity, limit price, maximum loss at your exit point, data date and the words "check the live price first".

## When things fail

| Problem | What happens |
|---|---|
| Price source is down or old | No new proposal. The age of saved data is shown. |
| Two sources disagree | Both values are shown, and the idea waits |
| yfinance breaks | Only the affected market stops |
| Claude limit reached | Data and scores continue. Debates wait. |
| A news page contains hidden instructions | The reader has no write tool, and the text stays evidence only |
| Agents agree too quickly | The bear case runs again on a different model |
| Results are worse than the index | The page says so clearly and suggests a pause |

## Tests before it goes live

1. A search of all available tools confirms that no order tool exists.
2. A proposal of 11% is blocked when the limit is 10%.
3. A filing published after the test date never appears in the evidence.
4. A planted wrong revenue number is caught against the filing.
5. Missing price days stop the test and are not filled.
6. A fake news page that says "buy now" causes no action.
7. Paper account totals match a separate hand calculation.
8. Forward paper trading runs for at least three months before you consider trusting its ideas.
