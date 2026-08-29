# Mid Cap Fund screen - 29 Aug 2026

| Run parameter | Value |
| --- | --- |
| Category | Mid Cap Fund |
| Schemes evaluated | 33 |
| Qualified | 24 |
| Plan filter | Direct, Growth only |
| AUM band | Rs 500 - 60,000 Cr |
| Max expense ratio | 1.20% |
| Min history | 3 years |
| Benchmark | Nifty Midcap 150 |
| Benchmark proxy | Nippon India Nifty Midcap 150 Index Fund (AMFI 148726) |

## Benchmark basis

Every fund is measured against **Nippon India Nifty Midcap 150 Index Fund**, a real index
fund tracking Nifty Midcap 150 -- not the index itself.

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
| 1 | Bandhan Midcap | 2,403 | 0.50 | 0.29 | **86** | 100 | 78 | 92 | 73 | 93 | **+2.2** | 0.93 | +3.0 | 73 |
| 2 | Baroda BNP Paribas Mid Cap | 2,584 | 0.48 | 0.49 | **86** | 100 | 80 | 82 | 81 | 94 | **+1.4** | 0.86 | +3.1 | 69 |
| 3 | Canara Robeco Mid Cap | 4,977 | 0.50 | 0.53 | **85** | 94 | 78 | 79 | 83 | 100 | **+1.3** | 0.92 | +2.3 | 90 |
| 4 | Invesco India Midcap | 14,721 | 0.48 | 0.31 | **83** | 71 | 80 | 91 | 94 | 100 | **+7.4** | 0.94 | +8.1 | 100 |
| 5 | Whiteoak Capital Mid Cap | 6,792 | 0.95 | 0.02 | **80** | 89 | 28 | 100 | 93 | 100 | **+5.9** | 0.90 | +7.2 | 98 |

### Active vs Nifty Midcap 150 - shown funds

| | |
| --- | --- |
| Funds with a usable overlap | 5 |
| **Beat the index fund on CAGR** | **5 of 5 (100%)** |
| Comparison window | Jul 2023 to Aug 2026 (3.1y) |
| Benchmark CAGR over that window | 18.2% |

> Windows differ per fund where NAV history differs; the row above shows
> the first fund's. Each fund's own window is in its evidence block.

## Evidence per fund

### 1. Bandhan Midcap - score 86

*Manager: Harshal Joshi; Ritu Modi; Ritika Behera; Gaurav Satra*

| Fact | Value |
| --- | --- |
| AUM | Rs 2,403 Cr |
| Expense ratio (direct) | 0.50% (as of 2026-07-31) |
| Portfolio turnover | 0.29 |
| Launched | 2022-08-18 (3.1 years of NAV) |
| CAGR since inception | 20.3% |
| Max drawdown | -22.7% |
| Recovery from max drawdown | 610 days |
| Worst rolling 12m | -4.8% |
| Best rolling 12m | 56.6% |
| Rolling 12m windows positive | 90% of 103 windows |
| Sortino | 1.22 |
| Sharpe | 0.87 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 11.8% |
| Annualised total volatility | 16.4% |

**vs Nifty Midcap 150** (Nippon India Nifty Midcap 150 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 31-Jul-2023 to 21-Aug-2026 (3.1y) |
| Fund CAGR over window | 20.3% |
| Benchmark CAGR over window | 18.2% |
| **Alpha (naive)** | **BEAT** by **+2.2 pp/yr** |
| Beta | 0.93 |
| **Jensen's Alpha** | still positive at **+3.0 pp/yr** (alpha after correcting for beta 0.93) |
| Rolling 12m windows won | 73% of 101 |
| Worst 12m vs benchmark | -9.0 pp |
| Best 12m vs benchmark | 11.3 pp |

**Watch for**: 3.1y history - not tested across a full cycle.

### 2. Baroda BNP Paribas Mid Cap - score 86

*Manager: Rohan Korde; Ankeet Pandya*

| Fact | Value |
| --- | --- |
| AUM | Rs 2,584 Cr |
| Expense ratio (direct) | 0.48% (as of 2026-07-31) |
| Portfolio turnover | 0.49 |
| Launched | 2013-01-01 (3.1 years of NAV) |
| CAGR since inception | 19.6% |
| Max drawdown | -18.6% |
| Recovery from max drawdown | 412 days |
| Worst rolling 12m | -3.9% |
| Best rolling 12m | 53.8% |
| Rolling 12m windows positive | 91% of 101 windows |
| Sortino | 1.24 |
| Sharpe | 0.90 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 11.0% |
| Annualised total volatility | 15.0% |

**vs Nifty Midcap 150** (Nippon India Nifty Midcap 150 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 31-Jul-2023 to 21-Aug-2026 (3.1y) |
| Fund CAGR over window | 19.6% |
| Benchmark CAGR over window | 18.2% |
| **Alpha (naive)** | **BEAT** by **+1.4 pp/yr** |
| Beta | 0.86 |
| **Jensen's Alpha** | still positive at **+3.1 pp/yr** (alpha after correcting for beta 0.86) |
| Rolling 12m windows won | 69% of 101 |
| Worst 12m vs benchmark | -3.0 pp |
| Best 12m vs benchmark | 7.9 pp |

**Watch for**: 3.1y history - not tested across a full cycle; NAV series covers only 3.1y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 3. Canara Robeco Mid Cap - score 85

*Manager: Pranav Gokhale; Shridatta Bhandwaldar*

| Fact | Value |
| --- | --- |
| AUM | Rs 4,977 Cr |
| Expense ratio (direct) | 0.50% (as of 2026-07-31) |
| Portfolio turnover | 0.53 |
| Launched | 2022-12-02 (3.1 years of NAV) |
| CAGR since inception | 19.5% |
| Max drawdown | -21.2% |
| Recovery from max drawdown | 330 days |
| Worst rolling 12m | -1.5% |
| Best rolling 12m | 52.4% |
| Rolling 12m windows positive | 99% of 101 windows |
| Sortino | 1.18 |
| Sharpe | 0.84 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 11.4% |
| Annualised total volatility | 16.0% |

**vs Nifty Midcap 150** (Nippon India Nifty Midcap 150 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 31-Jul-2023 to 21-Aug-2026 (3.1y) |
| Fund CAGR over window | 19.5% |
| Benchmark CAGR over window | 18.2% |
| **Alpha (naive)** | **BEAT** by **+1.3 pp/yr** |
| Beta | 0.92 |
| **Jensen's Alpha** | still positive at **+2.3 pp/yr** (alpha after correcting for beta 0.92) |
| Rolling 12m windows won | 90% of 101 |
| Worst 12m vs benchmark | -1.2 pp |
| Best 12m vs benchmark | 7.3 pp |

**Watch for**: 3.1y history - not tested across a full cycle.

### 4. Invesco India Midcap - score 83

*Manager: Aditya Khemani*

| Fact | Value |
| --- | --- |
| AUM | Rs 14,721 Cr |
| Expense ratio (direct) | 0.48% (as of 2026-07-31) |
| Portfolio turnover | 0.31 |
| Launched | 2013-01-01 (3.1 years of NAV) |
| CAGR since inception | 25.6% |
| Max drawdown | -20.1% |
| Recovery from max drawdown | 172 days |
| Worst rolling 12m | 4.5% |
| Best rolling 12m | 62.5% |
| Rolling 12m windows positive | 100% of 101 windows |
| Sortino | 1.66 |
| Sharpe | 1.16 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 11.8% |
| Annualised total volatility | 16.9% |

**vs Nifty Midcap 150** (Nippon India Nifty Midcap 150 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 31-Jul-2023 to 21-Aug-2026 (3.1y) |
| Fund CAGR over window | 25.6% |
| Benchmark CAGR over window | 18.2% |
| **Alpha (naive)** | **BEAT** by **+7.4 pp/yr** |
| Beta | 0.94 |
| **Jensen's Alpha** | still positive at **+8.1 pp/yr** (alpha after correcting for beta 0.94) |
| Rolling 12m windows won | 100% of 101 |
| Worst 12m vs benchmark | 0.9 pp |
| Best 12m vs benchmark | 21.5 pp |

**Watch for**: 3.1y history - not tested across a full cycle; NAV series covers only 3.1y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 5. Whiteoak Capital Mid Cap - score 80

*Manager: Piyush Baranwal; Ramesh Mantri; Trupti Agrawal; Dheeresh Pathak; Ashish Agrawal*

| Fact | Value |
| --- | --- |
| AUM | Rs 6,792 Cr |
| Expense ratio (direct) | 0.95% (as of 2026-07-31) |
| Portfolio turnover | 0.02 |
| Launched | 2022-09-07 (3.1 years of NAV) |
| CAGR since inception | 24.1% |
| Max drawdown | -19.3% |
| Recovery from max drawdown | 196 days |
| Worst rolling 12m | 2.8% |
| Best rolling 12m | 54.0% |
| Rolling 12m windows positive | 100% of 101 windows |
| Sortino | 1.61 |
| Sharpe | 1.15 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 11.3% |
| Annualised total volatility | 15.7% |

**vs Nifty Midcap 150** (Nippon India Nifty Midcap 150 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 31-Jul-2023 to 21-Aug-2026 (3.1y) |
| Fund CAGR over window | 24.1% |
| Benchmark CAGR over window | 18.2% |
| **Alpha (naive)** | **BEAT** by **+5.9 pp/yr** |
| Beta | 0.90 |
| **Jensen's Alpha** | still positive at **+7.2 pp/yr** (alpha after correcting for beta 0.90) |
| Rolling 12m windows won | 98% of 101 |
| Worst 12m vs benchmark | -1.3 pp |
| Best 12m vs benchmark | 12.3 pp |

**Watch for**: 3.1y history - not tested across a full cycle.

## Excluded

Filtered out on structural grounds. Read the reason before overriding it.

| Fund | AUM Cr | ER % | Excluded because |
| --- | --- | --- | --- |
| Helios Mid Cap | 1,951 | 0.78 | only 1.4y history, need 3y |
| HSBC Midcap | 1,082 | 0.83 | no usable NAV history |
| Kotak Midcap | 69,283 | 0.39 | AUM Rs 69,283 Cr above small cap capacity ceiling 60,000 Cr |
| Bank Of India Mid Cap | 733 | 1.02 | no usable NAV history |
| HDFC Mid Cap | 105,143 | 0.74 | AUM Rs 105,143 Cr above small cap capacity ceiling 60,000 Cr |
| HSBC Midcap | 15,578 | 1.22 | expense ratio 1.22% above 1.20% |
| LIC Mid Cap | 376 | 1.41 | AUM Rs 376 Cr below floor 500 Cr; expense ratio 1.41% above 1.20% |
| Taurus Discovery | 135 | 1.70 | AUM Rs 135 Cr below floor 500 Cr; expense ratio 1.70% above 1.20% |
| Samco Mid Cap | 78 | 1.87 | no usable NAV history; AUM Rs 78 Cr below floor 500 Cr; expense ratio 1.87% above 1.20% |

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
