# Flexi Cap Fund screen - 31 Aug 2026

| Run parameter | Value |
| --- | --- |
| Category | Flexi Cap Fund |
| Schemes evaluated | 47 |
| Qualified | 25 |
| Plan filter | Direct, Growth only |
| AUM band | Rs 500 - 60,000 Cr |
| Max expense ratio | 1.20% |
| Min history | 3 years |
| Benchmark | Nifty 500 |
| Benchmark proxy | Motilal Oswal Nifty 500 Index Fund (AMFI 147625) |

## Benchmark basis

Every fund is measured against **Motilal Oswal Nifty 500 Index Fund**, a real index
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
| 1 | Mirae Flexi Cap | 4,393 | 0.69 (Total TER) | 0.32 | **81** | 96 | 57 | 91 | 79 | 100 | **+1.5** | 0.97 | +1.7 | 88 |
| 2 | Invesco India Flexi Cap | 5,468 | 0.78 (Total TER) | 0.35 | **81** | 93 | 47 | 89 | 89 | 97 | **+7.8** | 1.03 | +7.6 | 79 |
| 3 | Canara Robeco Flexi Cap | 13,615 | 0.45 (BER) | 0.25 | **79** | 73 | 83 | 95 | 76 | 99 | **+1.0** | 0.93 | +1.5 | 90 |
| 4 | Edelweiss Flexi Cap | 3,589 | 0.76 (BER) | 0.50 | **78** | 98 | 49 | 81 | 75 | 99 | **+4.2** | 1.01 | +4.2 | 85 |
| 5 | Whiteoak Capital Flexi Cap | 9,136 | 0.83 (Total TER) | 0.02 | **77** | 82 | 41 | 100 | 85 | 100 | **+4.6** | 0.94 | +5.0 | 96 |

### Active vs Nifty 500 - shown funds

| | |
| --- | --- |
| Funds with a usable overlap | 5 |
| **Beat the index fund on CAGR** | **5 of 5 (100%)** |
| Comparison window | Aug 2023 to Aug 2026 (3.0y) |
| Benchmark CAGR over that window | 12.4% |

> Windows differ per fund where NAV history differs; the row above shows
> the first fund's. Each fund's own window is in its evidence block.

## Evidence per fund

### 1. Mirae Flexi Cap - score 81

*Manager: Varun Goel*

| Fact | Value |
| --- | --- |
| AUM | Rs 4,393 Cr |
| Expense ratio (direct) | 0.69% (Total TER) (as of 2026-08-31) |
| Portfolio turnover | 0.32 |
| Launched | 2023-02-24 (3.0 years of NAV) |
| CAGR since inception | 13.9% |
| Max drawdown | -16.1% |
| Recovery from max drawdown | 274 days |
| Worst rolling 12m | -0.1% |
| Best rolling 12m | 36.3% |
| Rolling 12m windows positive | 99% of 100 windows |
| Sortino | 0.79 |
| Sharpe | 0.57 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.1% |
| Annualised total volatility | 14.0% |

**vs Nifty 500** (Motilal Oswal Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Aug-2023 to 28-Aug-2026 (3.0y) |
| Fund CAGR over window | 13.9% |
| Benchmark CAGR over window | 12.4% |
| **Alpha (naive)** | **BEAT** by **+1.5 pp/yr** |
| Beta | 0.97 |
| **Jensen's Alpha** | still positive at **+1.7 pp/yr** (alpha after correcting for beta 0.97) |
| Rolling 12m windows won | 88% of 100 |
| Worst 12m vs benchmark | -5.5 pp |
| Best 12m vs benchmark | 5.9 pp |

**Watch for**: 3.0y history - not tested across a full cycle.

### 2. Invesco India Flexi Cap - score 81

*Manager: Taher Badshah; Fatema Pacha*

| Fact | Value |
| --- | --- |
| AUM | Rs 5,468 Cr |
| Expense ratio (direct) | 0.78% (Total TER) (as of 2026-08-31) |
| Portfolio turnover | 0.35 |
| Launched | 2022-02-14 (3.0 years of NAV) |
| CAGR since inception | 20.2% |
| Max drawdown | -19.4% |
| Recovery from max drawdown | 218 days |
| Worst rolling 12m | -2.4% |
| Best rolling 12m | 60.3% |
| Rolling 12m windows positive | 93% of 100 windows |
| Sortino | 1.32 |
| Sharpe | 0.92 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.8% |
| Annualised total volatility | 15.4% |

**vs Nifty 500** (Motilal Oswal Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Aug-2023 to 28-Aug-2026 (3.0y) |
| Fund CAGR over window | 20.2% |
| Benchmark CAGR over window | 12.4% |
| **Alpha (naive)** | **BEAT** by **+7.8 pp/yr** |
| Beta | 1.03 |
| **Jensen's Alpha** | still positive at **+7.6 pp/yr** (alpha after correcting for beta 1.03) |
| Rolling 12m windows won | 79% of 100 |
| Worst 12m vs benchmark | -7.0 pp |
| Best 12m vs benchmark | 20.7 pp |

**Watch for**: 3.0y history - not tested across a full cycle.

### 3. Canara Robeco Flexi Cap - score 79

*Manager: Pranav Gokhale; Shridatta Bhandwaldar*

| Fact | Value |
| --- | --- |
| AUM | Rs 13,615 Cr |
| Expense ratio (direct) | 0.45% (BER) (as of 2026-07-31) |
| Portfolio turnover | 0.25 |
| Launched | 2013-01-01 (3.0 years of NAV) |
| CAGR since inception | 13.5% |
| Max drawdown | -17.5% |
| Recovery from max drawdown | 356 days |
| Worst rolling 12m | -1.3% |
| Best rolling 12m | 40.8% |
| Rolling 12m windows positive | 94% of 100 windows |
| Sortino | 0.79 |
| Sharpe | 0.56 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 9.4% |
| Annualised total volatility | 13.3% |

**vs Nifty 500** (Motilal Oswal Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Aug-2023 to 28-Aug-2026 (3.0y) |
| Fund CAGR over window | 13.5% |
| Benchmark CAGR over window | 12.4% |
| **Alpha (naive)** | **BEAT** by **+1.0 pp/yr** |
| Beta | 0.93 |
| **Jensen's Alpha** | still positive at **+1.5 pp/yr** (alpha after correcting for beta 0.93) |
| Rolling 12m windows won | 90% of 100 |
| Worst 12m vs benchmark | -1.7 pp |
| Best 12m vs benchmark | 5.3 pp |

**Watch for**: 3.0y history - not tested across a full cycle; NAV series covers only 3.0y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 4. Edelweiss Flexi Cap - score 78

*Manager: Ashwani Agarwalla; Trideep Bhattacharya; Mehul Dalmia*

| Fact | Value |
| --- | --- |
| AUM | Rs 3,589 Cr |
| Expense ratio (direct) | 0.76% (BER) (as of 2026-07-31) |
| Portfolio turnover | 0.50 |
| Launched | 2015-02-03 (3.0 years of NAV) |
| CAGR since inception | 16.6% |
| Max drawdown | -19.0% |
| Recovery from max drawdown | 462 days |
| Worst rolling 12m | -5.0% |
| Best rolling 12m | 55.2% |
| Rolling 12m windows positive | 94% of 100 windows |
| Sortino | 1.02 |
| Sharpe | 0.73 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 10.4% |
| Annualised total volatility | 14.5% |

**vs Nifty 500** (Motilal Oswal Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Aug-2023 to 28-Aug-2026 (3.0y) |
| Fund CAGR over window | 16.6% |
| Benchmark CAGR over window | 12.4% |
| **Alpha (naive)** | **BEAT** by **+4.2 pp/yr** |
| Beta | 1.01 |
| **Jensen's Alpha** | still positive at **+4.2 pp/yr** (alpha after correcting for beta 1.01) |
| Rolling 12m windows won | 85% of 100 |
| Worst 12m vs benchmark | -1.2 pp |
| Best 12m vs benchmark | 14.3 pp |

**Watch for**: 3.0y history - not tested across a full cycle; NAV series covers only 3.0y but the fund dates to 2015 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 5. Whiteoak Capital Flexi Cap - score 77

*Manager: Piyush Baranwal; Ramesh Mantri; Trupti Agrawal; Dheeresh Pathak; Ashish Agrawal*

| Fact | Value |
| --- | --- |
| AUM | Rs 9,136 Cr |
| Expense ratio (direct) | 0.83% (Total TER) (as of 2026-08-31) |
| Portfolio turnover | 0.02 |
| Launched | 2022-08-02 (3.0 years of NAV) |
| CAGR since inception | 17.0% |
| Max drawdown | -15.6% |
| Recovery from max drawdown | 192 days |
| Worst rolling 12m | -0.0% |
| Best rolling 12m | 44.1% |
| Rolling 12m windows positive | 99% of 100 windows |
| Sortino | 1.13 |
| Sharpe | 0.81 (shown for factsheet cross-checking; Sortino is what this screen weighs) |
| Annualised downside deviation | 9.8% |
| Annualised total volatility | 13.6% |

**vs Nifty 500** (Motilal Oswal Nifty 500 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 16-Aug-2023 to 28-Aug-2026 (3.0y) |
| Fund CAGR over window | 17.0% |
| Benchmark CAGR over window | 12.4% |
| **Alpha (naive)** | **BEAT** by **+4.6 pp/yr** |
| Beta | 0.94 |
| **Jensen's Alpha** | still positive at **+5.0 pp/yr** (alpha after correcting for beta 0.94) |
| Rolling 12m windows won | 96% of 100 |
| Worst 12m vs benchmark | -1.6 pp |
| Best 12m vs benchmark | 10.2 pp |

**Watch for**: 3.0y history - not tested across a full cycle.

## Excluded

Filtered out on structural grounds. Read the reason before overriding it.

| Fund | AUM Cr | ER % | Excluded because |
| --- | --- | --- | --- |
| Helios Flexi Cap | 8,055 | 0.83 (Total TER) | only 2.8y history, need 3y |
| HSBC Flexi Cap | 5,718 | 1.33 (BER) | expense ratio 1.33% above 1.20% |
| Abakkus Flexi Cap | 6,338 | 0.83 (Total TER) | no usable NAV history |
| Franklin Multi Factor | 605 | 1.14 (Total TER) | no usable NAV history |
| Baroda BNP Paribas Flexi Cap | 1,263 | 1.35 (Total TER) | expense ratio 1.35% above 1.20% |
| Navi Flexi Cap | 290 | 0.71 (Total TER) | AUM Rs 290 Cr below floor 500 Cr |
| Motilal Oswal Diversified Equity Flexicap Passive FoF | 41 | 0.11 (Total TER) | no usable NAV history; AUM Rs 41 Cr below floor 500 Cr |
| NJ Flexi Cap | 2,699 | 0.92 (Total TER) | only 3.0y history, need 3y |
| Motilal Oswal Flexi Cap | 13,940 | 1.41 (BER) | expense ratio 1.41% above 1.20% |
| HDFC Flexicap | 110,736 | 0.74 (BER) | AUM Rs 110,736 Cr above small cap capacity ceiling 60,000 Cr |
| LIC MF Flexi Cap | 1,075 | 2.18 (BER) | expense ratio 2.18% above 1.20% |
| Trustmf Flexi Cap | 1,001 | 1.83 (Total TER) | only 2.3y history, need 3y; expense ratio 1.83% above 1.20% |
| Jioblackrock Flexi Cap | 3,271 | 1.11 (Total TER) | no usable NAV history |
| Capitalmind Flexi Cap | 452 | 1.79 (Total TER) | only 1.1y history, need 3y; AUM Rs 452 Cr below floor 500 Cr; expense ratio 1.79% above 1.20% |
| Unifi Flexi Cap | 227 | 1.46 (Total TER) | only 1.2y history, need 3y; AUM Rs 227 Cr below floor 500 Cr; expense ratio 1.46% above 1.20% |
| Parag Parikh Flexi Cap | 148,429 | 0.53 (BER) | AUM Rs 148,429 Cr above small cap capacity ceiling 60,000 Cr |
| SBI Flexicap | 22,897 | 1.27 (Total TER) | expense ratio 1.27% above 1.20% |
| Shriram Flexi Cap | 134 | 1.06 (Total TER) | AUM Rs 134 Cr below floor 500 Cr |
| Taurus Flexi Cap | 369 | 2.70 (Total TER) | AUM Rs 369 Cr below floor 500 Cr; expense ratio 2.70% above 1.20% |
| The Wealth Company Flexi Cap | 247 | 1.75 (Total TER) | no usable NAV history; AUM Rs 247 Cr below floor 500 Cr; expense ratio 1.75% above 1.20% |
| Old Bridge Flexi Cap | 256 | 1.54 (Total TER) | no usable NAV history; AUM Rs 256 Cr below floor 500 Cr; expense ratio 1.54% above 1.20% |
| Samco Flexi Cap | 266 | 1.81 (Total TER) | AUM Rs 266 Cr below floor 500 Cr; expense ratio 1.81% above 1.20% |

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
