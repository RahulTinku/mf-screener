# Small Cap Fund screen - 21 Aug 2026

| Run parameter | Value |
| --- | --- |
| Category | Small Cap Fund |
| Schemes evaluated | 35 |
| Qualified | 18 |
| Plan filter | Direct, Growth only |
| AUM band | Rs 500 - 60,000 Cr |
| Max expense ratio | 1.20% |
| Min history | 6 years |
| Benchmark | Nifty Smallcap 250 |
| Benchmark proxy | Nippon India Nifty Smallcap 250 Index Fund (AMFI 148519) |

## Benchmark basis

Every fund is measured against **Nippon India Nifty Smallcap 250 Index Fund**, a real index
fund tracking Nifty Smallcap 250 -- not the index itself.

An index TRI has no expense ratio, no tracking error and no cash drag,
so it is not a return any investor could have captured. The passive
product on the shelf is the honest hurdle: if an active fund beats the
index but loses to the index fund, the index fund still wins.

**Alpha is reported, not scored.** It is a realised trailing return, and
this screen exists precisely because those do not persist. Folding it
into the weights would turn a structural screen into a performance chase.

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
percentage points per year. `Beat %` = share of overlapping 12-month
windows the fund finished ahead. Neither affects `Score`.

| # | Fund | AUM Cr | ER % | Turnover | Score | Cap | Cost | Churn | Down | Cons | Alpha pp | Beat % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Bank Of India Small Cap | 2,819 | 0.45 | 0.81 | **86** | 100 | 83 | 64 | 88 | 88 | **+5.7** | 74 |
| 2 | Edelweiss Small Cap | 6,825 | 0.65 | 0.21 | **83** | 89 | 61 | 97 | 81 | 100 | **+3.5** | 72 |
| 3 | Invesco India Small Cap | 14,475 | 0.41 | 0.33 | **82** | 71 | 88 | 90 | 80 | 100 | **+5.7** | 79 |
| 4 | Canara Robeco Small Cap | 14,231 | 0.44 | 0.30 | **80** | 72 | 84 | 92 | 81 | 92 | **+1.8** | 64 |
| 5 | Sundaram Small Cap | 3,922 | 0.73 | 0.34 | **80** | 97 | 52 | 90 | 72 | 95 | **+2.5** | 68 |
| 6 | Union Small Cap | 2,402 | 0.79 | 0.42 | **79** | 100 | 46 | 85 | 78 | 91 | **+2.2** | 63 |
| 7 | Tata Small Cap | 12,696 | 0.50 | 0.09 | **79** | 75 | 78 | 100 | 81 | 74 | **+1.9** | 61 |
| 8 | Bandhan Small Cap | 28,466 | 0.33 | 0.23 | **76** | 46 | 97 | 96 | 86 | 82 | **+4.8** | 73 |
| 9 | ABSL Small Cap | 5,865 | 0.77 | 0.48 | **73** | 92 | 48 | 82 | 71 | 72 | -0.6 | 39 |
| 10 | Kotak Small Cap | 18,933 | 0.59 | 0.20 | **73** | 62 | 68 | 97 | 79 | 80 | **+0.6** | 49 |
| 11 | DSP Small Cap | 20,221 | 0.82 | 0.10 | **70** | 60 | 42 | 100 | 80 | 93 | **+2.5** | 65 |
| 12 | ITI Small Cap | 3,454 | 0.85 | 1.25 | **68** | 99 | 39 | 41 | 73 | 70 | **+2.0** | 75 |
| 13 | Franklin Small Cap | 14,466 | 1.04 | 0.38 | **65** | 71 | 18 | 88 | 76 | 86 | **+2.3** | 54 |
| 14 | Axis Small Cap | 30,088 | 0.77 | 0.47 | **64** | 44 | 48 | 83 | 80 | 100 | **+0.8** | 63 |
| 15 | SBI Small Cap | 39,955 | 0.74 | 0.14 | **62** | 32 | 51 | 100 | 82 | 88 | -1.6 | 43 |
| 16 | HDFC Small Cap | 41,679 | 0.76 | 0.08 | **61** | 30 | 49 | 100 | 76 | 94 | **+1.6** | 68 |
| 17 | ICICI Pru Smallcap | 9,533 | 1.18 | 1.14 | **58** | 81 | 2 | 46 | 75 | 94 | **+1.0** | 60 |
| 18 | Quant Small Cap | 34,069 | 0.95 | n/a | **55** | 39 | 28 | n/a | 90 | 81 | **+7.4** | 80 |

### Active vs Nifty Smallcap 250 - shown funds

| | |
| --- | --- |
| Funds with a usable overlap | 18 |
| **Beat the index fund on CAGR** | **16 of 18 (89%)** |
| Comparison window | Oct 2020 to Aug 2026 (5.8y) |
| Benchmark CAGR over that window | 24.7% |

> Windows differ per fund where NAV history differs; the row above shows
> the first fund's. Each fund's own window is in its evidence block.

## Evidence per fund

### 1. Bank Of India Small Cap - score 86

*Manager: Alok Singh; Nav Bhardwaj*

| Fact | Value |
| --- | --- |
| AUM | Rs 2,819 Cr |
| Expense ratio (direct) | 0.45% (as of 2026-06-30) |
| Portfolio turnover | 0.81 |
| Launched | 2018-12-19 (6.5 years of NAV) |
| CAGR since inception | 29.4% |
| Max drawdown | -32.1% |
| Recovery from max drawdown | 163 days |
| Worst rolling 12m | -12.1% |
| Best rolling 12m | 123.4% |
| Rolling 12m windows positive | 88% of 270 windows |
| Sortino | 1.68 |
| Annualised downside deviation | 13.9% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 30.4% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+5.7 pp/yr** |
| Rolling 12m windows won | 74% of 238 |
| Worst 12m vs benchmark | -17.3 pp |
| Best 12m vs benchmark | 18.4 pp |

### 2. Edelweiss Small Cap - score 83

*Manager: Dhruv Bhatia; Trideep Bhattacharya; Raj Koradia*

| Fact | Value |
| --- | --- |
| AUM | Rs 6,825 Cr |
| Expense ratio (direct) | 0.65% (as of 2026-07-31) |
| Portfolio turnover | 0.21 |
| Launched | 2019-02-07 (6.5 years of NAV) |
| CAGR since inception | 25.9% |
| Max drawdown | -35.7% |
| Recovery from max drawdown | 176 days |
| Worst rolling 12m | -6.7% |
| Best rolling 12m | 119.9% |
| Rolling 12m windows positive | 95% of 270 windows |
| Sortino | 1.48 |
| Annualised downside deviation | 13.4% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 28.3% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+3.5 pp/yr** |
| Rolling 12m windows won | 72% of 238 |
| Worst 12m vs benchmark | -17.8 pp |
| Best 12m vs benchmark | 13.6 pp |

### 3. Invesco India Small Cap - score 82

*Manager: Aditya Khemani; Taher Badshah*

| Fact | Value |
| --- | --- |
| AUM | Rs 14,475 Cr |
| Expense ratio (direct) | 0.41% (as of 2026-07-31) |
| Portfolio turnover | 0.33 |
| Launched | 2018-10-30 (6.5 years of NAV) |
| CAGR since inception | 25.8% |
| Max drawdown | -35.9% |
| Recovery from max drawdown | 203 days |
| Worst rolling 12m | -3.6% |
| Best rolling 12m | 104.4% |
| Rolling 12m windows positive | 96% of 270 windows |
| Sortino | 1.40 |
| Annualised downside deviation | 14.2% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 30.4% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+5.7 pp/yr** |
| Rolling 12m windows won | 79% of 238 |
| Worst 12m vs benchmark | -13.0 pp |
| Best 12m vs benchmark | 15.8 pp |

### 4. Canara Robeco Small Cap - score 80

*Manager: Pranav Gokhale; Shridatta Bhandwaldar*

| Fact | Value |
| --- | --- |
| AUM | Rs 14,231 Cr |
| Expense ratio (direct) | 0.44% (as of 2026-07-31) |
| Portfolio turnover | 0.30 |
| Launched | 2019-02-15 (6.5 years of NAV) |
| CAGR since inception | 25.1% |
| Max drawdown | -35.0% |
| Recovery from max drawdown | 174 days |
| Worst rolling 12m | -8.4% |
| Best rolling 12m | 122.7% |
| Rolling 12m windows positive | 89% of 270 windows |
| Sortino | 1.41 |
| Annualised downside deviation | 13.6% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 26.5% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+1.8 pp/yr** |
| Rolling 12m windows won | 64% of 238 |
| Worst 12m vs benchmark | -27.6 pp |
| Best 12m vs benchmark | 24.1 pp |

### 5. Sundaram Small Cap - score 80

*Manager: Rohit Seksaria; Shalav Saket*

| Fact | Value |
| --- | --- |
| AUM | Rs 3,922 Cr |
| Expense ratio (direct) | 0.73% (as of 2026-07-31) |
| Portfolio turnover | 0.34 |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 23.3% |
| Max drawdown | -40.8% |
| Recovery from max drawdown | 265 days |
| Worst rolling 12m | -5.8% |
| Best rolling 12m | 124.7% |
| Rolling 12m windows positive | 91% of 270 windows |
| Sortino | 1.25 |
| Annualised downside deviation | 13.8% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 27.2% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+2.5 pp/yr** |
| Rolling 12m windows won | 68% of 238 |
| Worst 12m vs benchmark | -19.1 pp |
| Best 12m vs benchmark | 11.3 pp |

**Watch for**: NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 6. Union Small Cap - score 79

*Manager: Pratik Dharmshi; Gaurav Chopra*

| Fact | Value |
| --- | --- |
| AUM | Rs 2,402 Cr |
| Expense ratio (direct) | 0.79% (as of 2026-07-31) |
| Portfolio turnover | 0.42 |
| Launched | 2014-06-10 (6.5 years of NAV) |
| CAGR since inception | 24.7% |
| Max drawdown | -36.6% |
| Recovery from max drawdown | 180 days |
| Worst rolling 12m | -8.1% |
| Best rolling 12m | 111.5% |
| Rolling 12m windows positive | 89% of 270 windows |
| Sortino | 1.31 |
| Annualised downside deviation | 14.2% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 27.0% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+2.2 pp/yr** |
| Rolling 12m windows won | 63% of 238 |
| Worst 12m vs benchmark | -22.0 pp |
| Best 12m vs benchmark | 18.3 pp |

**Watch for**: NAV series covers only 6.5y but the fund dates to 2014 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 7. Tata Small Cap - score 79

*Manager: Chandraprakash Padiyar; Jeetendra Khatri*

| Fact | Value |
| --- | --- |
| AUM | Rs 12,696 Cr |
| Expense ratio (direct) | 0.50% (as of 2026-07-31) |
| Portfolio turnover | 0.09 |
| Launched | 2018-11-13 (6.5 years of NAV) |
| CAGR since inception | 23.8% |
| Max drawdown | -33.8% |
| Recovery from max drawdown | 177 days |
| Worst rolling 12m | -16.6% |
| Best rolling 12m | 116.0% |
| Rolling 12m windows positive | 83% of 270 windows |
| Sortino | 1.34 |
| Annualised downside deviation | 13.3% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 26.6% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+1.9 pp/yr** |
| Rolling 12m windows won | 61% of 238 |
| Worst 12m vs benchmark | -27.5 pp |
| Best 12m vs benchmark | 24.8 pp |

### 8. Bandhan Small Cap - score 76

*Manager: Manish Gunwani; Kirthi Jain; Ritika Behera; Gaurav Satra*

| Fact | Value |
| --- | --- |
| AUM | Rs 28,466 Cr |
| Expense ratio (direct) | 0.33% (as of 2026-07-31) |
| Portfolio turnover | 0.23 |
| Launched | 2020-02-26 (6.5 years of NAV) |
| CAGR since inception | 30.7% |
| Max drawdown | -24.3% |
| Recovery from max drawdown | 604 days |
| Worst rolling 12m | -9.5% |
| Best rolling 12m | 112.2% |
| Rolling 12m windows positive | 83% of 271 windows |
| Sortino | 1.97 |
| Annualised downside deviation | 12.5% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 29.5% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+4.8 pp/yr** |
| Rolling 12m windows won | 73% of 238 |
| Worst 12m vs benchmark | -11.2 pp |
| Best 12m vs benchmark | 27.1 pp |

**Watch for**: AUM Rs 28,466 Cr - verify it still holds genuine small caps and has not drifted to mid cap.

### 9. ABSL Small Cap - score 73

*Manager: Abhinav Khandelwal; Dhaval Joshi*

| Fact | Value |
| --- | --- |
| AUM | Rs 5,865 Cr |
| Expense ratio (direct) | 0.77% (as of 2026-07-31) |
| Portfolio turnover | 0.48 |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 21.0% |
| Max drawdown | -39.2% |
| Recovery from max drawdown | 253 days |
| Worst rolling 12m | -9.4% |
| Best rolling 12m | 123.1% |
| Rolling 12m windows positive | 76% of 270 windows |
| Sortino | 1.05 |
| Annualised downside deviation | 14.3% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 24.2% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **TRAILED** by **-0.6 pp/yr** |
| Rolling 12m windows won | 39% of 238 |
| Worst 12m vs benchmark | -19.2 pp |
| Best 12m vs benchmark | 11.5 pp |

**Watch for**: NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only; TRAILS Nifty Smallcap 250 by 0.6 pp/yr over the 5.8y overlap - the index fund was the better holding.

### 10. Kotak Small Cap - score 73

*Manager: Harish Bihani*

| Fact | Value |
| --- | --- |
| AUM | Rs 18,933 Cr |
| Expense ratio (direct) | 0.59% (as of 2026-07-31) |
| Portfolio turnover | 0.20 |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 23.2% |
| Max drawdown | -36.5% |
| Recovery from max drawdown | 180 days |
| Worst rolling 12m | -11.3% |
| Best rolling 12m | 143.2% |
| Rolling 12m windows positive | 82% of 270 windows |
| Sortino | 1.38 |
| Annualised downside deviation | 12.5% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 25.3% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+0.6 pp/yr** |
| Rolling 12m windows won | 49% of 238 |
| Worst 12m vs benchmark | -28.0 pp |
| Best 12m vs benchmark | 18.2 pp |

**Watch for**: NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only; beat Nifty Smallcap 250 on CAGR (+0.6 pp/yr) but won only 49% of rolling 12m windows - the edge is concentrated in a few periods, not repeated.

### 11. DSP Small Cap - score 70

*Manager: Vinit Sambre*

| Fact | Value |
| --- | --- |
| AUM | Rs 20,221 Cr |
| Expense ratio (direct) | 0.82% (as of 2026-07-31) |
| Portfolio turnover | 0.10 |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 25.1% |
| Max drawdown | -35.7% |
| Recovery from max drawdown | 175 days |
| Worst rolling 12m | -5.2% |
| Best rolling 12m | 117.0% |
| Rolling 12m windows positive | 90% of 270 windows |
| Sortino | 1.42 |
| Annualised downside deviation | 13.4% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 27.2% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+2.5 pp/yr** |
| Rolling 12m windows won | 65% of 238 |
| Worst 12m vs benchmark | -20.8 pp |
| Best 12m vs benchmark | 13.2 pp |

**Watch for**: NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 12. ITI Small Cap - score 68

*Manager: Dhimant Shah; Alok Ranjan*

| Fact | Value |
| --- | --- |
| AUM | Rs 3,454 Cr |
| Expense ratio (direct) | 0.85% (as of 2026-07-31) |
| Portfolio turnover | 1.25 |
| Launched | 2020-02-17 (6.5 years of NAV) |
| CAGR since inception | 23.6% |
| Max drawdown | -38.5% |
| Recovery from max drawdown | 180 days |
| Worst rolling 12m | -18.6% |
| Best rolling 12m | 110.9% |
| Rolling 12m windows positive | 81% of 270 windows |
| Sortino | 1.15 |
| Annualised downside deviation | 15.3% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 26.8% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+2.0 pp/yr** |
| Rolling 12m windows won | 75% of 238 |
| Worst 12m vs benchmark | -31.6 pp |
| Best 12m vs benchmark | 13.6 pp |

**Watch for**: turnover 1.25 - the book turns over faster than once a year.

### 13. Franklin Small Cap - score 65

*Manager: R. Janakiraman; Sandeep Manam; Akhil Kalluri*

| Fact | Value |
| --- | --- |
| AUM | Rs 14,466 Cr |
| Expense ratio (direct) | 1.04% (as of 2026-07-31) |
| Portfolio turnover | 0.38 |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 23.0% |
| Max drawdown | -36.6% |
| Recovery from max drawdown | 254 days |
| Worst rolling 12m | -11.1% |
| Best rolling 12m | 115.2% |
| Rolling 12m windows positive | 86% of 270 windows |
| Sortino | 1.24 |
| Annualised downside deviation | 13.8% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 27.1% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+2.3 pp/yr** |
| Rolling 12m windows won | 54% of 238 |
| Worst 12m vs benchmark | -12.8 pp |
| Best 12m vs benchmark | 16.7 pp |

**Watch for**: NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 14. Axis Small Cap - score 64

*Manager: Tejas Sheth; Mayank Hyanki; Krishnaa N*

| Fact | Value |
| --- | --- |
| AUM | Rs 30,088 Cr |
| Expense ratio (direct) | 0.77% (as of 2026-07-31) |
| Portfolio turnover | 0.47 |
| Launched | 2013-12-05 (6.5 years of NAV) |
| CAGR since inception | 22.3% |
| Max drawdown | -33.7% |
| Recovery from max drawdown | 252 days |
| Worst rolling 12m | -4.8% |
| Best rolling 12m | 98.3% |
| Rolling 12m windows positive | 96% of 271 windows |
| Sortino | 1.32 |
| Annualised downside deviation | 12.3% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 25.6% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+0.8 pp/yr** |
| Rolling 12m windows won | 63% of 238 |
| Worst 12m vs benchmark | -27.7 pp |
| Best 12m vs benchmark | 16.1 pp |

**Watch for**: AUM Rs 30,088 Cr - verify it still holds genuine small caps and has not drifted to mid cap; NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 15. SBI Small Cap - score 62

*Manager: R. Srinivasan*

| Fact | Value |
| --- | --- |
| AUM | Rs 39,955 Cr |
| Expense ratio (direct) | 0.74% (as of 2026-07-31) |
| Portfolio turnover | 0.14 |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 21.4% |
| Max drawdown | -32.5% |
| Recovery from max drawdown | 174 days |
| Worst rolling 12m | -9.3% |
| Best rolling 12m | 106.1% |
| Rolling 12m windows positive | 87% of 272 windows |
| Sortino | 1.33 |
| Annualised downside deviation | 11.6% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 23.1% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **TRAILED** by **-1.6 pp/yr** |
| Rolling 12m windows won | 43% of 238 |
| Worst 12m vs benchmark | -30.0 pp |
| Best 12m vs benchmark | 17.2 pp |

**Watch for**: AUM Rs 39,955 Cr - verify it still holds genuine small caps and has not drifted to mid cap; NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only; TRAILS Nifty Smallcap 250 by 1.6 pp/yr over the 5.8y overlap - the index fund was the better holding.

### 16. HDFC Small Cap - score 61

*Manager: Chirag Setalvad; Dhruv Muchhal*

| Fact | Value |
| --- | --- |
| AUM | Rs 41,679 Cr |
| Expense ratio (direct) | 0.76% (as of 2026-06-30) |
| Portfolio turnover | 0.08 |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 23.2% |
| Max drawdown | -37.5% |
| Recovery from max drawdown | 181 days |
| Worst rolling 12m | -4.2% |
| Best rolling 12m | 123.3% |
| Rolling 12m windows positive | 91% of 270 windows |
| Sortino | 1.26 |
| Annualised downside deviation | 13.6% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 26.4% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+1.6 pp/yr** |
| Rolling 12m windows won | 68% of 238 |
| Worst 12m vs benchmark | -20.3 pp |
| Best 12m vs benchmark | 19.2 pp |

**Watch for**: AUM Rs 41,679 Cr - verify it still holds genuine small caps and has not drifted to mid cap; NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 17. ICICI Pru Smallcap - score 58

*Manager: Rajat Chandak; Sharmila D'Silva; Aatur Shah; Sakshat Goel; Gaurav Jain*

| Fact | Value |
| --- | --- |
| AUM | Rs 9,533 Cr |
| Expense ratio (direct) | 1.18% (as of 2026-07-31) |
| Portfolio turnover | 1.14 |
| Launched | 2013-01-02 (6.5 years of NAV) |
| CAGR since inception | 22.3% |
| Max drawdown | -38.5% |
| Recovery from max drawdown | 260 days |
| Worst rolling 12m | -5.3% |
| Best rolling 12m | 130.8% |
| Rolling 12m windows positive | 91% of 270 windows |
| Sortino | 1.27 |
| Annualised downside deviation | 12.8% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 25.7% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+1.0 pp/yr** |
| Rolling 12m windows won | 60% of 238 |
| Worst 12m vs benchmark | -24.4 pp |
| Best 12m vs benchmark | 16.8 pp |

**Watch for**: turnover 1.14 - the book turns over faster than once a year; NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

### 18. Quant Small Cap - score 55

*Manager: Sanjeev Sharma; Ankit A. Pande; Sandeep Tandon; Varun Pattani; Sameer Kate; Ayusha Kumbhat; Yug Tibrewal*

| Fact | Value |
| --- | --- |
| AUM | Rs 34,069 Cr |
| Expense ratio (direct) | 0.95% (as of 2026-07-31) |
| Portfolio turnover | n/a |
| Launched | 2013-01-01 (6.5 years of NAV) |
| CAGR since inception | 35.5% |
| Max drawdown | -34.7% |
| Recovery from max drawdown | 138 days |
| Worst rolling 12m | -10.7% |
| Best rolling 12m | 213.2% |
| Rolling 12m windows positive | 82% of 270 windows |
| Sortino | 1.98 |
| Annualised downside deviation | 14.9% |

**vs Nifty Smallcap 250** (Nippon India Nifty Smallcap 250 Index Fund)

| Fact | Value |
| --- | --- |
| Comparison window | 19-Oct-2020 to 18-Aug-2026 (5.8y) |
| Fund CAGR over window | 32.2% |
| Benchmark CAGR over window | 24.7% |
| **Alpha** | **BEAT** by **+7.4 pp/yr** |
| Rolling 12m windows won | 80% of 238 |
| Worst 12m vs benchmark | -7.7 pp |
| Best 12m vs benchmark | 42.1 pp |

**Watch for**: no data for churn; AUM Rs 34,069 Cr - verify it still holds genuine small caps and has not drifted to mid cap; NAV series covers only 6.5y but the fund dates to 2013 - likely a merger, ISIN change or reclassification, so risk stats above cover the shorter period only.

## Excluded

Filtered out on structural grounds. Read the reason before overriding it.

| Fund | AUM Cr | ER % | Excluded because |
| --- | --- | --- | --- |
| Mirae Small Cap | 5,221 | 0.34 | only 1.5y history, need 6y |
| Mahindra Manulife Small Cap | 5,086 | 0.43 | only 3.7y history, need 6y |
| Groww Small Cap | 573 | 0.59 | no usable NAV history |
| Trustmf Small Cap | 2,860 | 0.45 | only 1.8y history, need 6y |
| Helios Small Cap | 1,455 | 0.82 | no usable NAV history |
| UTI Small Cap | 5,263 | 0.86 | only 5.7y history, need 6y |
| Motilal Oswal Small Cap | 7,604 | 0.82 | only 2.6y history, need 6y |
| PGIM India Small Cap | 1,674 | 0.85 | only 5.0y history, need 6y |
| Bajaj Finserv Small Cap | 2,364 | 0.95 | only 1.1y history, need 6y |
| Baroda BNP Paribas Small Cap | 1,288 | 0.79 | only 2.8y history, need 6y |
| JM Small Cap | 868 | 0.95 | only 2.1y history, need 6y |
| HSBC Small Cap | 17,784 | 0.77 | only 3.7y history, need 6y |
| Quantum Small Cap | 254 | 0.70 | only 2.8y history, need 6y; AUM Rs 254 Cr below floor 500 Cr |
| LIC Small Cap | 758 | 1.44 | only 3.0y history, need 6y; expense ratio 1.44% above 1.20% |
| Nippon India Small Cap | 78,957 | 0.54 | AUM Rs 78,957 Cr above small cap capacity ceiling 60,000 Cr |
| HSBC Small Cap Equity | 298 | 1.09 | no usable NAV history; AUM Rs 298 Cr below floor 500 Cr |
| Samco Small Cap | 170 | 1.58 | no usable NAV history; AUM Rs 170 Cr below floor 500 Cr; expense ratio 1.58% above 1.20% |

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
