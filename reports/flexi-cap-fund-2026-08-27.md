# Flexi Cap Fund screen - 27 Aug 2026

| Run parameter | Value |
| --- | --- |
| Category | Flexi Cap Fund |
| Schemes evaluated | 47 |
| Qualified | 26 |
| Plan filter | Direct, Growth only |
| AUM band | Rs 500 - 60,000 Cr |
| Max expense ratio | 1.20% |
| Min history | 3 years |
| Benchmark | Nifty 500 |
| Benchmark proxy | Axis Nifty 500 Index Fund (AMFI 152731) |

## Benchmark basis

Every fund is measured against **Axis Nifty 500 Index Fund**, a real index
fund tracking Nifty 500 -- not the index itself.

An index TRI has no expense ratio, no tracking error and no cash drag,
so it is not a return any investor could have captured. The passive
product on the shelf is the honest hurdle: if an active fund beats the
index but loses to the index fund, the index fund still wins.

**Alpha is reported, not scored.** It is a realised trailing return, and
this screen exists precisely because those do not persist. Folding it
into the weights would turn a structural screen into a performance chase.

**Alpha here is naive -- it does not adjust for risk.** A fund that
simply carries more market risk than its benchmark (beta > 1) should
beat it in a rising market on CAGR alone; that is leverage, not skill.
**Jensen's Alpha** corrects for this: it is the return left over after
accounting for the fund's own beta, so it is the harder, more honest bar.
Both are shown below. Neither is scored, for the same reason.

> Jensen's Alpha and beta are single-factor (CAPM) estimates. They cannot
> see size or value factor tilts, which explain a meaningful share of
> small/mid-cap outperformance without any stock-picking skill involved --
> treat a positive Jensen's Alpha as 'unexplained by market risk alone',
> not as proof of manager skill.

> The comparison window is the overlap between each fund's NAV series and
> the benchmark's. Index funds are younger than most active funds, so this
> **window is usually shorter than the risk stats above it.** Both CAGRs in
> the alpha calculation are recomputed over that shared window - the
> headline `CAGR since inception` is not reused.

**Beat % is the number to read.** A single point-to-point alpha is one
draw dominated by its start date. The share of overlapping 12-month
windows the fund actually won shows whether the edge repeated.

> 🔴 **The benchmark overlap is only 2.1 years (Jul 2024 to Aug 2026).**
> 
> This is too short to distinguish skill from a favourable start date.
> The oldest index fund tracking Nifty 500 launched recently, so a
> longer comparison is not available at any price -- the data does not
> exist yet.
> 
> **Treat the Alpha and Beat % columns below as descriptive, not
> predictive.** Rank on the structural score; read alpha as context only.

## Scoring basis

Weights are deliberately tilted away from trailing returns, which do not
persist, and toward structural facts that do.

| Factor | Weight | Why it is forward-looking |
| --- | --- | --- |
| Capacity (AUM) | 30% | Size caps how much small cap alpha is executable at all |
| Cost | 20% | The only number known with certainty in advance |
| Churn | 15% | Reveals conviction vs momentum-renting; adds hidden impact cost |
| Downside behaviour | 20% | Risk discipline persists; return rank does not |
| Consistency | 10% | Spread of rolling windows, not one lucky start date |
| Trailing return | 5% | Capped low on purpose - near-zero persistence |

## Ranked

`Alpha` = fund CAGR minus benchmark CAGR over the shared window, in
percentage points per year (naive, not risk-adjusted). `Beta` = fund's
sensitivity to the benchmark. `Jensen α` = alpha after correcting for
that beta. `Beat %` = share of overlapping 12-month windows the fund
finished ahead. None of these affect `Score`.

| # | Fund | AUM Cr | ER % | Turnover | Score | Cap | Cost | Churn | Down | Cons | Alpha pp | Beta | Jensen α pp | Beat % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Mirae Flexi Cap | 4,393 | 0.43 | 0.32 | **87** | 96 | 86 | 91 | 79 | 100 | **+3.8** | 0.98 | +3.7 | 100 |
| 2 | Invesco India Flexi Cap | 5,468 | 0.52 | 0.35 | **87** | 93 | 76 | 89 | 88 | 97 | **+5.4** | 1.08 | +5.8 | 61 |
| 3 | Sundaram Flexi Cap | 1,999 | 0.62 | 0.40 | **81** | 100 | 64 | 86 | 71 | 91 | **+1.1** | 0.91 | +0.7 | 63 |
| 4 | Bank Of India Flexi Cap | 2,786 | 0.50 | 0.84 | **80** | 100 | 78 | 63 | 77 | 74 | **+2.9** | 1.11 | +3.4 | 52 |
| 5 | Mahindra Manulife Flexi Cap | 1,578 | 0.46 | 0.89 | **80** | 100 | 82 | 60 | 71 | 84 | -0.3 | 0.92 | -0.6 | 56 |

### Active vs Nifty 500 - shown funds

| | |
| --- | --- |
| Funds with a usable overlap | 5 |
| **Beat the index fund on CAGR** | **4 of 5 (80%)** |
| Comparison window | Jul 2024 to Aug 2026 (2.1y) |
| Benchmark CAGR over that window | 1.4% |

> Windows differ per fund where NAV history differs; the row above shows
> the first fund's. Each fund's own window is in its evidence block.

## Evidence per fund

### 1. Mirae Flexi Cap - score 87

*Manager: Varun Goel*

| Fact | Value |
| --- | --- |
| AUM | Rs 4,393 Cr |
| Expense ratio (direct) | 0.43% (as of 2026-07-31) |
| Portfolio turnover | 0.32 |
| Launched | 2023-02-24 (3.0 years of NAV) |
| CAGR since inception | 13.9% |
| Max drawdown | -16.1% |
| Recovery from max drawdown | 274 days |
| Worst rolling 12m | -0.1% |
| Best rolling 12m | 36.3% |
| Rolling 12m windows positive | 99% of 98 windows |
| Sortino | 0.78 |
| Sharpe | 0.56 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.1% |
| Annualised total volatility | 14.0% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 5.2% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+3.8 pp/yr** |
| Beta | 0.98 |
| **Jensen's Alpha** | still positive at **+3.7 pp/yr** (alpha after correcting for beta 0.98) |
| Rolling 12m windows won | 100% of 54 |
| Worst 12m vs benchmark | 2.0 pp |
| Best 12m vs benchmark | 6.1 pp |

**Watch for**: 3.0y history - not tested across a full cycle.

### 2. Invesco India Flexi Cap - score 87

*Manager: Taher Badshah; Fatema Pacha*

| Fact | Value |
| --- | --- |
| AUM | Rs 5,468 Cr |
| Expense ratio (direct) | 0.52% (as of 2026-07-31) |
| Portfolio turnover | 0.35 |
| Launched | 2022-02-14 (3.0 years of NAV) |
| CAGR since inception | 20.0% |
| Max drawdown | -19.4% |
| Recovery from max drawdown | 218 days |
| Worst rolling 12m | -2.4% |
| Best rolling 12m | 60.3% |
| Rolling 12m windows positive | 93% of 98 windows |
| Sortino | 1.30 |
| Sharpe | 0.91 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.8% |
| Annualised total volatility | 15.4% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 6.8% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+5.4 pp/yr** |
| Beta | 1.08 |
| **Jensen's Alpha** | still positive at **+5.8 pp/yr** (alpha after correcting for beta 1.08) |
| Rolling 12m windows won | 61% of 54 |
| Worst 12m vs benchmark | -6.7 pp |
| Best 12m vs benchmark | 10.0 pp |

**Watch for**: 3.0y history - not tested across a full cycle.

### 3. Sundaram Flexi Cap - score 81

*Manager: S. Bharath; Sandeep Agarwal; Shalav Saket*

| Fact | Value |
| --- | --- |
| AUM | Rs 1,999 Cr |
| Expense ratio (direct) | 0.62% (as of 2026-07-31) |
| Portfolio turnover | 0.40 |
| Launched | 2022-09-06 (3.0 years of NAV) |
| CAGR since inception | 11.0% |
| Max drawdown | -15.7% |
| Recovery from max drawdown | 356 days |
| Worst rolling 12m | -4.0% |
| Best rolling 12m | 34.9% |
| Rolling 12m windows positive | 89% of 98 windows |
| Sortino | 0.54 |
| Sharpe | 0.38 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 9.4% |
| Annualised total volatility | 13.1% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 2.5% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+1.1 pp/yr** |
| Beta | 0.91 |
| **Jensen's Alpha** | still positive at **+0.7 pp/yr** (alpha after correcting for beta 0.91) |
| Rolling 12m windows won | 63% of 54 |
| Worst 12m vs benchmark | -4.3 pp |
| Best 12m vs benchmark | 6.4 pp |

**Watch for**: 3.0y history - not tested across a full cycle.

### 4. Bank Of India Flexi Cap - score 80

*Manager: Alok Singh*

| Fact | Value |
| --- | --- |
| AUM | Rs 2,786 Cr |
| Expense ratio (direct) | 0.50% (as of 2026-06-30) |
| Portfolio turnover | 0.84 |
| Launched | 2020-06-29 (3.0 years of NAV) |
| CAGR since inception | 22.1% |
| Max drawdown | -23.7% |
| Recovery from max drawdown | 512 days |
| Worst rolling 12m | -7.0% |
| Best rolling 12m | 67.2% |
| Rolling 12m windows positive | 77% of 98 windows |
| Sortino | 1.23 |
| Sharpe | 0.91 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 13.1% |
| Annualised total volatility | 17.7% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 4.3% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+2.9 pp/yr** |
| Beta | 1.11 |
| **Jensen's Alpha** | still positive at **+3.4 pp/yr** (alpha after correcting for beta 1.11) |
| Rolling 12m windows won | 52% of 54 |
| Worst 12m vs benchmark | -7.8 pp |
| Best 12m vs benchmark | 13.5 pp |

**Watch for**: 3.0y history - not tested across a full cycle; NAV series covers only 3.0y but the fund dates to 2020 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 5. Mahindra Manulife Flexi Cap - score 80

*Manager: Fatema Pacha; Neelesh Dhamnaskar*

| Fact | Value |
| --- | --- |
| AUM | Rs 1,578 Cr |
| Expense ratio (direct) | 0.46% (as of 2026-06-30) |
| Portfolio turnover | 0.89 |
| Launched | 2021-08-23 (3.0 years of NAV) |
| CAGR since inception | 12.3% |
| Max drawdown | -16.9% |
| Recovery from max drawdown | 419 days |
| Worst rolling 12m | -3.1% |
| Best rolling 12m | 40.2% |
| Rolling 12m windows positive | 84% of 98 windows |
| Sortino | 0.65 |
| Sharpe | 0.47 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 9.7% |
| Annualised total volatility | 13.5% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 1.1% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **TRAILED** by **-0.3 pp/yr** |
| Beta | 0.92 |
| **Jensen's Alpha** | negative at **-0.6 pp/yr** (alpha after correcting for beta 0.92) |
| Rolling 12m windows won | 56% of 54 |
| Worst 12m vs benchmark | -2.6 pp |
| Best 12m vs benchmark | 2.4 pp |

**Watch for**: 3.0y history - not tested across a full cycle; TRAILS Nifty 500 by 0.3 pp/yr over the 2.1y overlap - the index fund was the better holding.

## Excluded

Filtered out on structural grounds. Read the reason before overriding it.

| Fund | AUM Cr | ER % | Excluded because |
| --- | --- | --- | --- |
| Abakkus Flexi Cap | 6,338 | 0.41 | no usable NAV history |
| Helios Flexi Cap | 8,055 | 0.80 | only 2.8y history, need 3y |
| Jioblackrock Flexi Cap | 3,271 | 0.50 | no usable NAV history |
| HSBC Flexi Cap | 5,718 | 1.33 | expense ratio 1.33% above 1.20% |
| Trustmf Flexi Cap | 1,001 | 0.64 | only 2.3y history, need 3y |
| Navi Flexi Cap | 290 | 0.51 | AUM Rs 290 Cr below floor 500 Cr |
| Franklin Multi Factor | 605 | 1.16 | no usable NAV history |
| NJ Flexi Cap | 2,699 | 0.86 | only 2.9y history, need 3y |
| The Wealth Company Flexi Cap | 247 | 0.30 | no usable NAV history; AUM Rs 247 Cr below floor 500 Cr |
| HDFC Flexicap | 110,736 | 0.75 | AUM Rs 110,736 Cr above small cap capacity ceiling 60,000 Cr |
| LIC MF Flexi Cap | 1,075 | 2.18 | expense ratio 2.18% above 1.20% |
| Motilal Oswal Diversified Equity Flexicap Passive FoF | 41 | 0.43 | no usable NAV history; AUM Rs 41 Cr below floor 500 Cr |
| Parag Parikh Flexi Cap | 148,429 | 0.53 | AUM Rs 148,429 Cr above small cap capacity ceiling 60,000 Cr |
| Unifi Flexi Cap | 227 | 1.41 | only 1.2y history, need 3y; AUM Rs 227 Cr below floor 500 Cr; expense ratio 1.41% above 1.20% |
| SBI Flexicap | 22,897 | 1.27 | expense ratio 1.27% above 1.20% |
| Motilal Oswal Flexi Cap | 13,940 | 1.57 | expense ratio 1.57% above 1.20% |
| Capitalmind Flexi Cap | 452 | 1.72 | only 1.0y history, need 3y; AUM Rs 452 Cr below floor 500 Cr; expense ratio 1.72% above 1.20% |
| Shriram Flexi Cap | 134 | 1.10 | AUM Rs 134 Cr below floor 500 Cr |
| Old Bridge Flexi Cap | 256 | 0.83 | no usable NAV history; AUM Rs 256 Cr below floor 500 Cr |
| Taurus Flexi Cap | 369 | 2.04 | AUM Rs 369 Cr below floor 500 Cr; expense ratio 2.04% above 1.20% |
| Samco Flexi Cap | 266 | 1.94 | AUM Rs 266 Cr below floor 500 Cr; expense ratio 1.94% above 1.20% |

## What this screen cannot see

- **Portfolio holdings.** Neither upstream publishes them, so actual
  small cap purity, sector concentration and overlap with the index are
  unverified. Check the monthly factsheet before committing.
- **Fund manager tenure.** The manager's name is available; the date they
  took over the fund is not. A strong long-run record may belong to
  someone who has since left.
- **Whether the mandate changed.** Category reclassifications and mandate
  drift are not visible in a NAV series.
- **Your tax position, existing holdings and overlap.** A fund that is
  excellent standalone may be redundant next to what you already own.
- **Survivorship.** Funds that closed or merged are not in the AMFI
  master, so the surviving population already excludes the worst
  outcomes. The true active-vs-passive record is worse than shown.
- **Pre-benchmark history.** The index fund is younger than most active
  funds here, so alpha says nothing about the years before it launched.

_Not investment advice. This is a hypothesis generator. Verify every number against the scheme factsheet before investing._
