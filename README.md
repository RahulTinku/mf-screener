# mf-screener

A CLI tool that ranks Indian equity mutual funds on **structural factors** — not trailing returns.

Most screeners sort by "best 3-year CAGR." That's return chasing with extra steps. Equity fund return persistence is close to zero across periods — the top fund this year is nearly random next year.

This tool scores on things that actually persist: fund size, cost, manager conviction, downside behaviour, and consistency. Trailing return gets **5% weight. On purpose.**

---

## Quick start

**Requirements:** Python 3.9+, internet access (fetches live data on first run).

> **Don't have Python?** Download it from [python.org](https://python.org/downloads) — any 3.9+ version works. Check with `python --version` or `python3 --version`.

```bash
git clone https://github.com/RahulTinku/mf-screener.git
cd mf-screener
python run.py --category "Small Cap Fund"
```

No packages to install — uses Python's standard library only.

Output: a ranked Markdown report and a structured JSON report at
`reports/{category}-YYYY-MM-DD.{md,json}`, plus a short summary in the terminal.
The JSON report is automatically added to the static viewer's manifest.

The first run downloads scheme data and may take 1–3 minutes depending on category size.

---

## How fund selection works

This tool does **not** take individual fund names as input. You pick a SEBI category, and it automatically screens every **Direct, Growth** scheme in that category.

| You provide | The tool fetches |
|---|---|
| `--category "Small Cap Fund"` | All direct-growth small cap schemes from Kuvera |
| Filters (`--min-aum`, `--min-years`, etc.) | Which of those qualify or get excluded |

**Where fund names appear:**
- **Terminal** — top N ranked funds printed after the run
- **Report** — full ranked table, detailed evidence for top N, and excluded funds with reasons

There is no `--fund` flag or search-by-name option. To check one specific fund, run its category and find it in the report.

**Supported categories** (must match exactly):

| Category | Notes |
|---|---|
| Small Cap Fund | |
| Mid Cap Fund | |
| Flexi Cap Fund | |
| Large Cap Fund | |
| Large & Mid Cap fund | Lowercase "fund" — matches Kuvera's label |
| Multi Cap Fund | |
| Value Fund | |
| Focused Fund | |
| Contra Fund | |
| ELSS | |

`--category` defaults to `"Small Cap Fund"` if omitted.

---

## What it produces

Fund names are in the report — you don't pass them in.

```
# Small Cap Fund screen — 21 Aug 2026
Schemes evaluated: 35 | Qualified: 18 | Direct, Growth only

# | Fund                    | AUM Cr | ER %  | Turnover | Score | Alpha pp | Beat %
1 | Bank Of India Small Cap |  2,819 | 0.45  |   0.81   |  85   |  +5.7    |  74
2 | Edelweiss Small Cap     |  6,825 | 0.65  |   0.21   |  79   |  +3.5    |  72
3 | Invesco India Small Cap | 14,475 | 0.41  |   0.33   |  79   |  +5.7    |  79
4 | Tata Small Cap          | 12,696 | 0.50  |   0.09   |  76   |  +1.9    |  61
5 | Canara Robeco Small Cap | 14,231 | 0.44  |   0.30   |  76   |  +1.8    |  64
```

Full report: detailed evidence per fund, benchmark comparison, excluded funds with reasons, limitations.

See [`reports/`](reports/) for real outputs.

---

## How it scores

Weights are tilted away from trailing returns (which don't persist) toward structural facts:

| Factor | Weight | Why it's forward-looking |
|---|---|---|
| **Capacity (AUM)** | 30% | A Rs 40,000 Cr "small cap" fund is a mid cap fund in practice |
| **Cost (ER)** | 20% | The only number known with certainty in advance. Compounds every year. |
| **Churn (turnover)** | 15% | Low turnover = conviction. High turnover = momentum-renting + hidden impact cost |
| **Downside behaviour** | 20% | Max drawdown + recovery speed + Sortino ratio |
| **Consistency** | 10% | Distribution of rolling 12-month windows, not one lucky start date |
| **Trailing return** | 5% | Capped low — near-zero persistence across periods |

Hard filters (not scored, just excluded): AUM < Rs 500 Cr, AUM > Rs 60,000 Cr, ER > 1.20%. Min NAV history is set by `--min-years` (no default — recommended: 6).

**Alpha is reported, not scored.** It's a realised trailing return — folding it into the weights would make this a performance chase wearing different clothes.

---

## Install

```bash
git clone https://github.com/RahulTinku/mf-screener.git
cd mf-screener
```

**Runtime:** no third-party packages — stdlib only (`urllib`, `ssl`, `json`, `argparse`).

**Development / tests:** pytest is in the `dev` dependency group (see [Running tests](#running-tests)).

Data is fetched live from public APIs (Kuvera, MFAPI, AMFI) on first run and cached in `./data/` for 12–24 hours.

---

## Run

```bash
# Basic
python run.py --category "Small Cap Fund"

# With filters
python run.py --category "Mid Cap Fund" --min-years 6 --min-aum 500 --max-aum 50000

# Remove period bias — all funds measured over the same window
python run.py --category "Small Cap Fund" --min-years 6 --common-window

# Skip benchmark comparison
python run.py --category "ELSS" --no-benchmark

# Show top 5 in detail (default: 10)
python run.py --category "Flexi Cap Fund" --top 5
```

Report saves to `reports/{category}-{date}.md` and `.json` automatically.

### Open the report viewer locally

From the repository root, generate at least one report:

```bash
# macOS / Linux
python3 run.py --category "Flexi Cap Fund" --top 5 --common-window

# Windows
python run.py --category "Flexi Cap Fund" --top 5 --common-window
```

Then start a local web server:

```bash
# macOS / Linux
python3 -m http.server 8000 --directory reports

# Windows
python -m http.server 8000 --directory reports
```

Keep that terminal running. In a second terminal, open the viewer:

```bash
# macOS
open http://localhost:8000

# Linux
xdg-open http://localhost:8000

# Windows (Command Prompt)
start http://localhost:8000
```

Or visit <http://localhost:8000> manually. Choose a category and, when multiple
runs exist, a report date. Press `Ctrl+C` in the server terminal when finished.

Do not open `reports/index.html` directly with `file://`; browsers block the
JSON requests used to load the report data.

### Host the viewer publicly

Use `reports` as the publish directory on Netlify, Cloudflare Pages, Render
Static Sites, or any ordinary static host. No build command is required. Each
screener run updates `reports/index.json`, so committed JSON reports appear in
the category selector without editing the page.

---

## All options

```
--category          Fund category to screen (see supported categories above)
--min-years N       Minimum NAV history in years (recommended: 6)
--min-aum Cr        AUM floor in Rs crore
--max-aum Cr        AUM ceiling in Rs crore
--max-expense %     Expense ratio ceiling (default hard limit: 1.20%)
--top N             Funds to show in detail (default: 10)

--common-window     Measure all funds over the same shared time window.
                    Removes the bias that punishes older funds for surviving
                    crashes younger funds were never exposed to.

--benchmark-code    AMFI scheme code to use as benchmark (overrides default)
--no-benchmark      Skip benchmark comparison entirely

--out PATH          Custom output file path
--cache-dir PATH    Cache directory (default: ./data)
--verbose           Debug logging
```

---

## What to expect in the report

Each run produces a markdown file with:

1. **Run parameters** — what filters were applied, which benchmark was used
2. **Scoring methodology** — weights and rationale
3. **Ranked table** — all qualified funds sorted by score, with sub-scores and alpha
4. **Active vs passive summary** — how many funds beat the index fund, over what window
5. **Evidence per fund** (top N) — AUM, expense ratio, turnover, max drawdown, recovery days, rolling 12m distribution, Sortino, Sharpe, beta, Jensen's alpha, beat rate
6. **Excluded funds** — every fund that failed a filter, and why
7. **Limitations** — what the tool cannot see (holdings, manager tenure changes, mandate drift, survivorship bias)

---

## Risk metrics computed

For each fund, the tool computes a full behavioural suite from daily NAV data:

| Metric | What it measures |
|---|---|
| **CAGR** | Annualised return since inception (or over the common window) |
| **Max Drawdown** | Worst peak-to-trough percentage fall in NAV history |
| **Recovery Days** | Days from the trough to regain the prior peak — what matters for SIP investors |
| **Sortino Ratio** | `(CAGR − 6%) / downside deviation` — penalises only downside volatility, not upside. More honest than Sharpe for equity funds. |
| **Sharpe Ratio** | `(CAGR − 6%) / total volatility` — included for factsheet cross-checking only |
| **Downside Deviation** | Annualised std dev of negative daily returns. Denominator is total days, not just bad days — prevents funds with rare bad days from looking artificially safe. |
| **Rolling 12m windows** | Every overlapping 12-month return in the NAV history. Shows the *distribution* of outcomes, not one lucky start date. |
| **Rolling win rate** | % of 12-month windows with a positive return |
| **Beta** | CAPM linear regression of daily fund returns vs benchmark. A beta of 1.2 means the fund amplifies index moves by 20%. |
| **Naive Alpha** | Fund CAGR − Benchmark CAGR over the shared window (in percentage points per year) |
| **Jensen's Alpha** | `Fund CAGR − (6% + beta × (Benchmark CAGR − 6%))` — the return left over *after accounting for leverage*. A fund with beta 1.3 needs to return 30% more than the risk premium just to break even on Jensen's. Much harder bar than naive alpha. |
| **Beat %** | Share of overlapping 12-month windows the fund finished ahead of the benchmark. A single point-to-point alpha is one draw dominated by its start date. Beat % shows whether the edge *repeated*. |

**Risk-free rate**: fixed at 6% (approximate Indian government rate) across all metrics for consistency.

---

## Benchmark comparison

Funds are compared against a **real index fund**, not the index itself.

An index TRI has no expense ratio, no tracking error, and no cash drag — it's not a return any investor could have captured. The passive product on the shelf is the honest hurdle.

Defaults:
- Small Cap → Nippon India Nifty Smallcap 250 Index Fund
- Mid Cap → Nifty Midcap 150 Index Fund
- Large Cap → Nifty 50 Index Fund
- Diversified (Flexi/Multi/Value/Focused/Contra/ELSS) → Nifty 500 Index Fund

When multiple index funds track the same index, the one with the deepest NAV history is used (longest overlap = most reliable alpha estimate).

---

## What this tool cannot tell you

- **Current holdings** — Kuvera/MFAPI don't publish portfolio-level data
- **Manager tenure** — whether the manager who built the track record is still there
- **Mandate drift** — a "small cap fund" quietly holding large caps
- **Survivorship bias** — funds that closed or merged are not in the dataset
- **Future returns** — no tool can

This is a hypothesis generator, not a buy list.

---

## Data sources

All public, unauthenticated:
- **Kuvera API** — scheme master, AUM, expense ratio, turnover, trailing returns
- **MFAPI** — full daily NAV history (used for drawdown, recovery, rolling windows, Sortino)
- **AMFI** — daily NAV file for benchmark index fund lookup

Fund names in reports are scheme names (e.g. "Tata Small Cap"), not AMC names. The scheme master list comes from Kuvera.

Responses are cached locally (scheme list: 24h, NAV series: 12h) to avoid rate-limiting on repeat runs.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `category 'X' not in Kuvera master` | Category string must match exactly (see table above) |
| `data fetch failed` | Check network access to api.kuvera.in, api.mfapi.in, www.amfiindia.com |
| No funds qualified | Loosen filters: `--min-years 4`, raise `--max-aum`, etc. |
| Want one fund only | Run its category; search the report for the name |

---

## Disclaimer

This tool is a screening aid for research purposes. It does not constitute investment advice. The author is not a SEBI-registered Research Analyst or Investment Adviser. All investment decisions are your own.

---

## Running tests

```bash
pip install pytest
pytest tests/ -v
```

The test suite covers scoring logic, risk metrics, benchmark comparison, CAPM calculations, and period-bias handling. No network calls are made during tests — all data is synthetic.

---

## Contributing

PRs welcome. Areas that would improve the tool:
- Portfolio overlap detection across funds you already hold
- Score history tracking (week-over-week trend)
- Additional categories (International, Hybrid)
- Better handling of funds with missing turnover data
- `--list-schemes` to print fund names in a category without a full screen

---

## License

MIT
