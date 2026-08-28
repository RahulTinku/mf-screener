# Focused Fund screen - 27 Aug 2026

| Run parameter | Value |
| --- | --- |
| Category | Focused Fund |
| Schemes evaluated | 28 |
| Qualified | 21 |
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
| 1 | Canara Robeco Focused | 2,872 | 0.48 | 0.38 | **86** | 100 | 80 | 88 | 78 | 90 | **+3.8** | 0.93 | +3.5 | 67 |
| 2 | Kotak Focused | 4,457 | 0.60 | 0.27 | **84** | 96 | 67 | 94 | 80 | 100 | **+5.7** | 0.98 | +5.6 | 100 |
| 3 | Invesco India Focused | 6,065 | 0.49 | 0.29 | **83** | 91 | 79 | 92 | 80 | 74 | **+5.1** | 1.06 | +5.4 | 37 |
| 4 | Bandhan Focused | 2,086 | 0.67 | 0.41 | **82** | 100 | 59 | 86 | 79 | 99 | **+4.4** | 1.03 | +4.5 | 64 |
| 5 | Edelweiss Focused | 1,044 | 0.85 | 0.29 | **77** | 100 | 39 | 92 | 72 | 92 | **+1.8** | 1.02 | +1.9 | 67 |

### Active vs Nifty 500 - shown funds

| | |
| --- | --- |
| Funds with a usable overlap | 5 |
| **Beat the index fund on CAGR** | **5 of 5 (100%)** |
| Comparison window | Jul 2024 to Aug 2026 (2.1y) |
| Benchmark CAGR over that window | 1.4% |

> Windows differ per fund where NAV history differs; the row above shows
> the first fund's. Each fund's own window is in its evidence block.

## Evidence per fund

### 1. Canara Robeco Focused - score 86

*Manager: Shridatta Bhandwaldar; Amit Kadam*

| Fact | Value |
| --- | --- |
| AUM | Rs 2,872 Cr |
| Expense ratio (direct) | 0.48% (as of 2026-07-31) |
| Portfolio turnover | 0.38 |
| Launched | 2021-05-17 (3.1 years of NAV) |
| CAGR since inception | 14.4% |
| Max drawdown | -16.5% |
| Recovery from max drawdown | 328 days |
| Worst rolling 12m | -3.1% |
| Best rolling 12m | 45.6% |
| Rolling 12m windows positive | 88% of 102 windows |
| Sortino | 0.89 |
| Sharpe | 0.63 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 9.5% |
| Annualised total volatility | 13.4% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 5.2% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+3.8 pp/yr** |
| Beta | 0.93 |
| **Jensen's Alpha** | still positive at **+3.5 pp/yr** (alpha after correcting for beta 0.93) |
| Rolling 12m windows won | 67% of 54 |
| Worst 12m vs benchmark | -2.2 pp |
| Best 12m vs benchmark | 9.9 pp |

**Watch for**: 3.1y history - not tested across a full cycle.

### 2. Kotak Focused - score 84

*Manager: Shibani Kurian*

| Fact | Value |
| --- | --- |
| AUM | Rs 4,457 Cr |
| Expense ratio (direct) | 0.60% (as of 2026-07-31) |
| Portfolio turnover | 0.27 |
| Launched | 2019-07-10 (3.1 years of NAV) |
| CAGR since inception | 16.3% |
| Max drawdown | -17.9% |
| Recovery from max drawdown | 357 days |
| Worst rolling 12m | -0.9% |
| Best rolling 12m | 43.4% |
| Rolling 12m windows positive | 99% of 102 windows |
| Sortino | 1.04 |
| Sharpe | 0.74 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 9.9% |
| Annualised total volatility | 14.0% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 7.0% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+5.7 pp/yr** |
| Beta | 0.98 |
| **Jensen's Alpha** | still positive at **+5.6 pp/yr** (alpha after correcting for beta 0.98) |
| Rolling 12m windows won | 100% of 54 |
| Worst 12m vs benchmark | 1.1 pp |
| Best 12m vs benchmark | 10.7 pp |

**Watch for**: 3.1y history - not tested across a full cycle; NAV series covers only 3.1y but the fund dates to 2019 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 3. Invesco India Focused - score 83

*Manager: Taher Badshah; Hiten Jain*

| Fact | Value |
| --- | --- |
| AUM | Rs 6,065 Cr |
| Expense ratio (direct) | 0.49% (as of 2026-07-31) |
| Portfolio turnover | 0.29 |
| Launched | 2020-09-29 (3.1 years of NAV) |
| CAGR since inception | 23.5% |
| Max drawdown | -21.7% |
| Recovery from max drawdown | 590 days |
| Worst rolling 12m | -8.2% |
| Best rolling 12m | 73.8% |
| Rolling 12m windows positive | 76% of 102 windows |
| Sortino | 1.60 |
| Sharpe | 1.11 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.9% |
| Annualised total volatility | 15.8% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 6.5% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+5.1 pp/yr** |
| Beta | 1.06 |
| **Jensen's Alpha** | still positive at **+5.4 pp/yr** (alpha after correcting for beta 1.06) |
| Rolling 12m windows won | 37% of 54 |
| Worst 12m vs benchmark | -13.5 pp |
| Best 12m vs benchmark | 10.1 pp |

**Watch for**: 3.1y history - not tested across a full cycle; NAV series covers only 3.1y but the fund dates to 2020 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only; beat Nifty 500 on CAGR (+5.1 pp/yr) but won only 37% of rolling 12m windows - the edge is concentrated in a few periods, not repeated.

### 4. Bandhan Focused - score 82

*Manager: Manish Gunwani; Kirthi Jain; Ritika Behera; Gaurav Satra; Rahul Agarwal*

| Fact | Value |
| --- | --- |
| AUM | Rs 2,086 Cr |
| Expense ratio (direct) | 0.67% (as of 2026-07-31) |
| Portfolio turnover | 0.41 |
| Launched | 2013-01-01 (3.1 years of NAV) |
| CAGR since inception | 15.7% |
| Max drawdown | -17.8% |
| Recovery from max drawdown | 322 days |
| Worst rolling 12m | -3.2% |
| Best rolling 12m | 48.6% |
| Rolling 12m windows positive | 94% of 103 windows |
| Sortino | 0.94 |
| Sharpe | 0.65 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.3% |
| Annualised total volatility | 14.9% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 5.8% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+4.4 pp/yr** |
| Beta | 1.03 |
| **Jensen's Alpha** | still positive at **+4.5 pp/yr** (alpha after correcting for beta 1.03) |
| Rolling 12m windows won | 64% of 55 |
| Worst 12m vs benchmark | -8.1 pp |
| Best 12m vs benchmark | 12.2 pp |

**Watch for**: 3.1y history - not tested across a full cycle; NAV series covers only 3.1y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 5. Edelweiss Focused - score 77

*Manager: Sumanta Khan; Amit Vora; Trideep Bhattacharya; Mehul Dalmia*

| Fact | Value |
| --- | --- |
| AUM | Rs 1,044 Cr |
| Expense ratio (direct) | 0.85% (as of 2026-07-31) |
| Portfolio turnover | 0.29 |
| Launched | 2022-08-01 (3.1 years of NAV) |
| CAGR since inception | 14.5% |
| Max drawdown | -17.1% |
| Recovery from max drawdown | 463 days |
| Worst rolling 12m | -5.7% |
| Best rolling 12m | 48.1% |
| Rolling 12m windows positive | 89% of 102 windows |
| Sortino | 0.83 |
| Sharpe | 0.58 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.3% |
| Annualised total volatility | 14.6% |

**vs Nifty 500** (Axis Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Jul-2024 to 18-Aug-2026 (2.1y) |
| Fund CAGR over window | 3.2% |
| Benchmark CAGR over window | 1.4% |
| **Alpha (naive)** | **BEAT** by **+1.8 pp/yr** |
| Beta | 1.02 |
| **Jensen's Alpha** | still positive at **+1.9 pp/yr** (alpha after correcting for beta 1.02) |
| Rolling 12m windows won | 67% of 54 |
| Worst 12m vs benchmark | -3.1 pp |
| Best 12m vs benchmark | 3.1 pp |

**Watch for**: 3.1y history - not tested across a full cycle.

## Excluded

Filtered out on structural grounds. Read the reason before overriding it.

| Fund | AUM Cr | ER % | Excluded because |
| --- | --- | --- | --- |
| Old Bridge Focused | 3,995 | 1.14 | only 2.6y history, need 3y |
| Quant Focused | 850 | 1.84 | expense ratio 1.84% above 1.20% |
| Motilal Oswal Focused | 1,693 | 1.79 | expense ratio 1.79% above 1.20% |
| Union Focused | 448 | 1.27 | AUM Rs 448 Cr below floor 500 Cr; expense ratio 1.27% above 1.20% |
| ICICI Pru Focused | 17,764 | 1.22 | expense ratio 1.22% above 1.20% |
| JM Focused | 289 | 1.25 | AUM Rs 289 Cr below floor 500 Cr; expense ratio 1.25% above 1.20% |
| LIC MF Focused | 173 | 2.93 | AUM Rs 173 Cr below floor 500 Cr; expense ratio 2.93% above 1.20% |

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
