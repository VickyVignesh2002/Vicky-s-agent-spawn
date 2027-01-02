# P9. Stock Research and Paper Trading

> **Update, 1 January 2027:** this module now exists as agent files in [modules/personal/09-stock-research](../../../modules/personal/09-stock-research/MODULE.md). There is no app, web console or `hive-core` service. Where this design page differs, the module folder is right.

Status: design page. Technical details are in [architecture.md](architecture.md).

> **Important:** this is a research and learning tool. It is not a SEBI-registered adviser, and it cannot know what a price will do. You can lose money. Speak to a registered adviser before you act on a large decision.

## In simple terms

A team of agents will study markets, companies and filings. Some argue for an idea and others argue against it. Code then checks the risk and position size. The result is a clear proposal with reasons, sources and a point where the idea would be wrong.

It trades with pretend money by default. If you choose to buy something real, you place the order yourself in your broker's app.

## What it covers

| Part | What it does |
|---|---|
| Research and signal generation | Finds ideas from price, results, valuation and news |
| Validation | Tests an idea on past data and looks for false results |
| Portfolio construction | Suggests position sizes and checks overlap with what you hold |
| Execution | Records paper trades, and prepares a ticket that you can copy by hand |
| Risk and operations | Applies limits, tracks losses, and checks for missing or old data |
| Suggestor | Gives a short list: study, wait or avoid, with reasons |
| Filings and alternative data | Reads company filings, plus public data such as job posts and product launches |
| Market analysis | Shows trend, breadth, valuation, volatility and sector strength |
| Which market to choose | Compares markets by access, cost, currency, tax questions and risk for you |
| Which company to study | Ranks companies and shows both sides of each case |
| Multi-persona debate | Value, growth, quality, technical and risk views challenge each other |
| Event-driven proposals | Prepares plans around results, dividends, splits and policy dates |
| Added by me: prediction score | Checks later if its confidence was justified |
| Added by me: no-trade answer | "Do nothing" is a normal and valid result |
| Added by me: simple benchmark | Compares every strategy with a plain index fund |

## How it helps you

Example: you ask, "Is this company worth studying?" The team reads recent filings and prices. The bull agent points to rising margins. The bear agent finds that one customer provides much of the revenue. The judge says "wait" and lists two facts to check in the next results. A paper position is recorded only if you ask for it.

- You see the case against an idea, not only the case for it.
- You learn with no money at risk.
- Position limits are fixed in code, so an excited model cannot pass them.
- You get a record that shows whether the system is any good.

## What you will see

The company, prices and numbers below are examples.

```text
+----------------------------------------------------------------+
| STOCK RESEARCH          MODE: PAPER        Data: previous day  |
+----------------------------------------------------------------+
| EXAMPLE LTD                     View: WAIT     Confidence 55%  |
| For:      margins up in 3 results                              |
| Against:  one customer is 38% of revenue                       |
| Wrong if: next results show lower cash flow                    |
| Sources:  4 filings, 2 news, 1 price series                    |
| [Full debate]  [Add paper trade]  [Copy ticket]  [Watch]       |
+----------------------------------------------------------------+
| PAPER ACCOUNT   -1.2% this month      Index: +0.4%             |
| RISK            Largest position 8%   Limit 10%                |
| FORECASTS       24 scored             Overconfident by 9 pts   |
+----------------------------------------------------------------+
```

## What it depends on

| Needs | Why | Status now |
|---|---|---|
| NSE India connector in Claude | Past prices and market figures | Connected. It describes its data as historical and for education. |
| yfinance | Prices for other markets | Not installed. Unofficial, and can break. |
| Company and exchange filings | Main evidence | Public pages. Access must be tested. |
| R3 radar | Event and news alerts | Not built |
| Your goals, time frame and loss limit | Every size and proposal depends on them | Missing |
| Your residence and account type | Rules differ for NRIs | Must be confirmed |
| Kite MCP server | Optional view of holdings | Not connected. Order tools would be removed. |

### If you live outside India

An Indian citizen who lives abroad may count as a non-resident Indian (NRI) for banking and investment. This changes which account is needed. Please confirm your status with your bank or a tax adviser before any real trade.

Zerodha's [NRI support page](https://support.zerodha.com/category/account-opening/nri-account-opening/trading/articles/segments-in-which-nris-are-allowed-to-trade) showed this on 1 January 2027. Other brokers may differ.

| Type of trade | NRO non-PIS account | NRE PIS account |
|---|---|---|
| Buy shares and hold | Allowed | Allowed |
| Same-day trading | Allowed | Not allowed |
| Futures and options | Allowed | Not allowed |
| Margin trading facility | Not allowed | Not confirmed |
| Currency and commodity | Not allowed | Not confirmed |

### Why orders are placed by hand

- Since 1 April 2026, orders through a broker API in India must come from a registered static IP address, according to [Fyers](https://support.fyers.in/portal/en/kb/articles/what-are-the-new-sebi-rules-for-retail-algo-trading-from-april-01-2026).
- [Angel One](https://www.angelone.in/news/market-updates/nse-limits-static-ip-access-in-retail-algo-trading-sets-penalties-for-brokers) reports an NSE circular from 20 November 2026. It limits this access to "tech-savvy" retail investors, who sign that they accept responsibility for algorithm losses. I could not open the original circular.
- A language model can be wrong or tricked by text in a news page. It should not control money.

## How to configure it

```yaml
# config/modules/p9.yaml
enabled: true
engine: auto
gate: G3
mode: paper                  # the only trading mode in this design
schedule: "18:00 Mon-Fri"    # local time, after the Indian market closes
markets: [NSE]
watchlist: []
style: long_term             # long_term, swing or learning
paper_capital: 100000        # pretend money, in INR
limits:
  max_position_percent: 10
  max_sector_percent: 25
  max_new_ideas_per_week: 3
  pause_after_paper_loss_percent: 8
  futures_and_options: false
  borrowed_money: false
personas: [value, growth, quality, technical, risk]
benchmark: "NIFTY 50"
```

| You want | Change |
|---|---|
| Learn only, without ideas | `style: learning` |
| Follow certain companies | Add them to `watchlist` |
| More caution | Lower `max_position_percent` |
| Fewer tokens | Use three personas, or run weekly |
| Another market | Add it to `markets` after checking your account allows it |

The limits above are cautious starting values that I chose. They are not personal advice.

## What it will not do

- It will not place, change or cancel a real order. No order tool is connected.
- It will not promise returns or give "sure" tips.
- It will not use private company information.
- It will not suggest borrowed money, futures or options in the first version.
- It does not use live prices. Zerodha lists live data in a ₹500 a month plan, which is outside your budget.
- A good past test does not prove future profit.

## Questions for you

| Question | Default |
|---|---|
| Are you an NRI for banking and tax? | Set in your local profile. Paper trades only. |
| What is the goal and time frame? | Long-term learning, 5 years or more |
| How large a fall could you accept? | Unknown, so sizes stay small |
| Which markets interest you? | NSE first |
| Do you already hold shares or funds? | No data, so overlap cannot be checked |
