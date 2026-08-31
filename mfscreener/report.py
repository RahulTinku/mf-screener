"""Markdown report rendering."""
from __future__ import annotations

import datetime as dt
from typing import Dict, List

from .scoring import Scored, Thresholds

# Below this the benchmark overlap is too short to say anything about skill.
# Nifty 500 index funds in India all launched in 2024, so this fires routinely
# for flexicap, multicap, focused, value, contra and ELSS screens.
MIN_TRUSTWORTHY_BENCHMARK_YEARS = 3.0


def _fmt(value, spec: str = ",.1f", dash: str = "n/a") -> str:
    if value is None:
        return dash
    try:
        if isinstance(value, float) and value != value:  # NaN
            return dash
        return format(value, spec)
    except (TypeError, ValueError):
        return dash


def _er_label(fundamentals) -> str:
    """Expense ratio with source label: Total TER from Groww, or BER from Kuvera."""
    value = _fmt(fundamentals.expense_ratio, ".2f")
    suffix = " (Total TER)" if fundamentals.expense_ratio_is_total else " (BER)"
    return f"{value}{suffix}"


def _benchmark_of(ranked: List[Scored]):
    """The benchmark actually used, taken from the first fund that has one."""
    for s in ranked:
        if s.benchmark is not None and s.benchmark.scheme_name:
            return s.benchmark
    return None


def render(
    ranked: List[Scored],
    rejected: List[Scored],
    *,
    category: str,
    weights: Dict[str, float],
    thresholds: Thresholds,
    top_n: int,
) -> str:
    today = dt.date.today()
    lines: List[str] = []
    add = lines.append
    bench = _benchmark_of(ranked)

    add(f"# {category} screen - {today:%d %b %Y}")
    add("")
    add("| Run parameter | Value |")
    add("| --- | --- |")
    add(f"| Category | {category} |")
    add(f"| Schemes evaluated | {len(ranked) + len(rejected)} |")
    add(f"| Qualified | {len(ranked)} |")
    add(f"| Plan filter | Direct, Growth only |")
    add(f"| AUM band | Rs {thresholds.min_aum_cr:,.0f} - {thresholds.max_aum_cr:,.0f} Cr |")
    add(f"| Max expense ratio | {thresholds.max_expense_ratio:.2f}% |")
    add(f"| Min history | {thresholds.min_years_history:.0f} years |")
    if bench is not None:
        add(f"| Benchmark | {bench.label} |")
        add(f"| Benchmark proxy | {bench.scheme_name} (AMFI {bench.scheme_code}) |")
    else:
        add("| Benchmark | none resolved - alpha columns omitted |")
    add("")

    if bench is not None:
        add("## Benchmark basis")
        add("")
        add(f"Every fund is measured against **{bench.scheme_name}**, a real index")
        add(f"fund tracking {bench.label} -- not the index itself.")
        add("")
        add("An index TRI has no expense ratio, no tracking error and no cash drag,")
        add("so it is not a return any investor could have captured. The passive")
        add("product on the shelf is the honest hurdle: if an active fund beats the")
        add("index but loses to the index fund, the index fund still wins.")
        add("")
        add("**Alpha is reported, not scored.** It is a realised trailing return, and")
        add("this screen exists precisely because those do not persist. Folding it")
        add("into the weights would turn a structural screen into a performance chase.")
        add("")
        add("**Alpha here is naive -- it does not adjust for risk.** A fund that")
        add("simply carries more market risk than its benchmark (beta > 1) should")
        add("beat it in a rising market on CAGR alone; that is leverage, not skill.")
        add("**Jensen's Alpha** corrects for this: it is the return left over after")
        add("accounting for the fund's own beta, so it is the harder, more honest bar.")
        add("Both are shown below. Neither is scored, for the same reason.")
        add("")
        add("> Jensen's Alpha and beta are single-factor (CAPM) estimates. They cannot")
        add("> see size or value factor tilts, which explain a meaningful share of")
        add("> small/mid-cap outperformance without any stock-picking skill involved --")
        add("> treat a positive Jensen's Alpha as 'unexplained by market risk alone',")
        add("> not as proof of manager skill.")
        add("")
        add("> The comparison window is the overlap between each fund's NAV series and")
        add("> the benchmark's. Index funds are younger than most active funds, so this")
        add("> **window is usually shorter than the risk stats above it.** Both CAGRs in")
        add("> the alpha calculation are recomputed over that shared window - the")
        add("> headline `CAGR since inception` is not reused.")
        add("")
        add("**Beat % is the number to read.** A single point-to-point alpha is one")
        add("draw dominated by its start date. The share of overlapping 12-month")
        add("windows the fund actually won shows whether the edge repeated.")
        add("")
        _render_short_window_warning(add, bench)

    add("## Scoring basis")
    add("")
    add("Weights are deliberately tilted away from trailing returns, which do not")
    add("persist, and toward structural facts that do.")
    add("")
    add("| Factor | Weight | Why it is forward-looking |")
    add("| --- | --- | --- |")
    add(f"| Capacity (AUM) | {weights['capacity']:.0%} | Size caps how much small cap alpha is executable at all |")
    add(f"| Cost | {weights['cost']:.0%} | The only number known with certainty in advance |")
    add(f"| Churn | {weights['churn']:.0%} | Reveals conviction vs momentum-renting; adds hidden impact cost |")
    add(f"| Downside behaviour | {weights['downside']:.0%} | Risk discipline persists; return rank does not |")
    add(f"| Consistency | {weights['consistency']:.0%} | Spread of rolling windows, not one lucky start date |")
    add(f"| Trailing return | {weights['trailing_return']:.0%} | Capped low on purpose - near-zero persistence |")
    add("")

    add("## Ranked")
    add("")
    if bench is not None:
        add("`Alpha` = fund CAGR minus benchmark CAGR over the shared window, in")
        add("percentage points per year (naive, not risk-adjusted). `Beta` = fund's")
        add("sensitivity to the benchmark. `Jensen α` = alpha after correcting for")
        add("that beta. `Beat %` = share of overlapping 12-month windows the fund")
        add("finished ahead. None of these affect `Score`.")
        add("")
        add("| # | Fund | AUM Cr | ER % | Turnover | Score | Cap | Cost | Churn | Down | Cons | Alpha pp | Beta | Jensen \u03b1 pp | Beat % |")
        add("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    else:
        add("| # | Fund | AUM Cr | ER % | Turnover | Score | Cap | Cost | Churn | Down | Cons |")
        add("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")

    for i, s in enumerate(ranked[:top_n], start=1):
        f = s.fundamentals
        c = s.components
        row = (
            f"| {i} | {s.display_name} | {_fmt(f.aum_cr, ',.0f')} | "
            f"{_er_label(f)} | {_fmt(f.portfolio_turnover, '.2f')} | "
            f"**{s.total:.0f}** | {_fmt(c.get('capacity'), '.0f')} | "
            f"{_fmt(c.get('cost'), '.0f')} | {_fmt(c.get('churn'), '.0f')} | "
            f"{_fmt(c.get('downside'), '.0f')} | {_fmt(c.get('consistency'), '.0f')} |"
        )
        if bench is not None:
            row += f" {_alpha_cell(s)} | {_beta_cell(s)} | {_jensen_cell(s)} | {_beat_cell(s)} |"
        add(row)
    add("")

    if bench is not None:
        _render_benchmark_summary(add, ranked[:top_n], bench)

    add("## Evidence per fund")
    add("")
    for i, s in enumerate(ranked[:top_n], start=1):
        _render_one(add, i, s)

    if rejected:
        add("## Excluded")
        add("")
        add("Filtered out on structural grounds. Read the reason before overriding it.")
        add("")
        add("| Fund | AUM Cr | ER % | Excluded because |")
        add("| --- | --- | --- | --- |")
        for s in sorted(rejected, key=lambda x: x.total, reverse=True):
            f = s.fundamentals
            add(
                f"| {s.display_name} | {_fmt(f.aum_cr, ',.0f')} | "
                f"{_er_label(f)} | {'; '.join(s.rejected_because)} |"
            )
        add("")

    add("## What this screen cannot see")
    add("")
    add("- **Portfolio holdings.** Neither upstream publishes them, so actual")
    add("  small cap purity, sector concentration and overlap with the index are")
    add("  unverified. Check the monthly factsheet before committing.")
    add("- **Fund manager tenure.** The manager's name is available; the date they")
    add("  took over the fund is not. A strong long-run record may belong to")
    add("  someone who has since left.")
    add("- **Whether the mandate changed.** Category reclassifications and mandate")
    add("  drift are not visible in a NAV series.")
    add("- **Your tax position, existing holdings and overlap.** A fund that is")
    add("  excellent standalone may be redundant next to what you already own.")
    if bench is not None:
        add("- **Survivorship.** Funds that closed or merged are not in the AMFI")
        add("  master, so the surviving population already excludes the worst")
        add("  outcomes. The true active-vs-passive record is worse than shown.")
        add("- **Pre-benchmark history.** The index fund is younger than most active")
        add("  funds here, so alpha says nothing about the years before it launched.")
    add("")
    add("_Not investment advice. This is a hypothesis generator. Verify every"
        " number against the scheme factsheet before investing._")
    add("")

    return "\n".join(lines)


def _render_short_window_warning(add, bench) -> None:
    """Refuse to let a two-year alpha read as evidence of skill.

    Silence here would be the worst failure mode of this whole feature: a
    confident-looking number in a column, computed over a window far too short
    to mean anything, sitting next to risk stats computed over six years.
    """
    if bench.years is None or bench.years >= MIN_TRUSTWORTHY_BENCHMARK_YEARS:
        return

    add(f"> 🔴 **The benchmark overlap is only {bench.years:.1f} years"
        f" ({bench.start:%b %Y} to {bench.end:%b %Y}).**")
    add("> ")
    add("> This is too short to distinguish skill from a favourable start date.")
    add(f"> The oldest index fund tracking {bench.label} launched recently, so a")
    add("> longer comparison is not available at any price -- the data does not")
    add("> exist yet.")
    add("> ")
    add("> **Treat the Alpha and Beat % columns below as descriptive, not")
    add("> predictive.** Rank on the structural score; read alpha as context only.")
    add("")


def _alpha_cell(s: Scored) -> str:
    bm = s.benchmark
    if bm is None or not bm.usable:
        return "n/a"
    sign = "+" if bm.alpha_pct >= 0 else ""
    return f"**{sign}{bm.alpha_pct:.1f}**" if bm.alpha_pct >= 0 else f"**{sign}{bm.alpha_pct:.1f}**"


def _beta_cell(s: Scored) -> str:
    bm = s.benchmark
    if bm is None or bm.beta is None:
        return "n/a"
    return f"{bm.beta:.2f}"


def _jensen_cell(s: Scored) -> str:
    bm = s.benchmark
    if bm is None or bm.jensen_alpha_pct is None:
        return "n/a"
    sign = "+" if bm.jensen_alpha_pct >= 0 else ""
    return f"{sign}{bm.jensen_alpha_pct:.1f}"


def _beat_cell(s: Scored) -> str:
    bm = s.benchmark
    if bm is None or bm.beat_rate_pct is None:
        return "n/a"
    return f"{bm.beat_rate_pct:.0f}"


def _render_benchmark_summary(add, ranked: List[Scored], bench) -> None:
    """The headline active-vs-passive result, before any per-fund detail.

    Without this the reader has to scan a column and do the counting, which is
    exactly where confirmation bias enters.
    """
    usable = [s for s in ranked if s.benchmark is not None and s.benchmark.usable]
    if not usable:
        return

    winners = [s for s in usable if s.benchmark.alpha_pct > 0]
    window = usable[0].benchmark

    add(f"### Active vs {bench.label} - shown funds")
    add("")
    add("| | |")
    add("| --- | --- |")
    add(f"| Funds with a usable overlap | {len(usable)} |")
    add(f"| **Beat the index fund on CAGR** | **{len(winners)} of {len(usable)}"
        f" ({len(winners) / len(usable) * 100:.0f}%)** |")
    if window.start and window.end:
        add(f"| Comparison window | {window.start:%b %Y} to {window.end:%b %Y}"
            f" ({_fmt(window.years, '.1f')}y) |")
    add(f"| Benchmark CAGR over that window | {_fmt(window.bench_cagr_pct, '.1f')}% |")
    add("")
    add("> Windows differ per fund where NAV history differs; the row above shows")
    add("> the first fund's. Each fund's own window is in its evidence block.")
    add("")


def _render_one(add, index: int, s: Scored) -> None:
    f = s.fundamentals
    r = s.risk

    add(f"### {index}. {s.display_name} - score {s.total:.0f}")
    add("")
    add(f"*Manager: {f.fund_manager or 'not published'}*")
    add("")

    add("| Fact | Value |")
    add("| --- | --- |")
    add(f"| AUM | Rs {_fmt(f.aum_cr, ',.0f')} Cr |")
    add(f"| Expense ratio (direct) | {_fmt(f.expense_ratio, '.2f')}%"
        f"{' (Total TER)' if f.expense_ratio_is_total else ' (BER)'} "
        f"(as of {f.expense_ratio_date or 'n/a'}) |")
    add(f"| Portfolio turnover | {_fmt(f.portfolio_turnover, '.2f')} |")
    add(f"| Launched | {f.start_date or 'n/a'} "
        f"({_fmt(r.years_of_history, '.1f')} years of NAV) |")
    add(f"| CAGR since inception | {_fmt(r.cagr_pct, '.1f')}% |")
    add(f"| Max drawdown | {_fmt(r.max_drawdown_pct, '.1f')}% |")
    recovery = (
        "still underwater"
        if r.still_underwater
        else f"{_fmt(r.recovery_days, ',.0f')} days"
    )
    add(f"| Recovery from max drawdown | {recovery} |")
    add(f"| Worst rolling 12m | {_fmt(r.worst_12m_pct, '.1f')}% |")
    add(f"| Best rolling 12m | {_fmt(r.best_12m_pct, '.1f')}% |")
    add(f"| Rolling 12m windows positive | "
        f"{_fmt(r.rolling_12m_positive_rate, '.0f')}% of {r.rolling_windows} windows |")
    add(f"| Sortino | {_fmt(r.sortino, '.2f')} |")
    add(f"| Sharpe | {_fmt(r.sharpe, '.2f')} "
        f"(shown for factsheet cross-checking; Sortino is what this screen weighs) |")
    add(f"| Annualised downside deviation | {_fmt(r.downside_deviation_pct, '.1f')}% |")
    add(f"| Annualised total volatility | {_fmt(r.std_dev_pct, '.1f')}% |")
    add("")

    _render_benchmark_block(add, s)

    if s.flags:
        add("**Watch for**: " + "; ".join(s.flags) + ".")
        add("")


def _render_benchmark_block(add, s: Scored) -> None:
    bm = s.benchmark
    if bm is None:
        return
    if not bm.usable:
        add(f"*No usable overlap with {bm.label or 'the benchmark'} - fund and index"
            f" fund do not share 12 months of NAV history.*")
        add("")
        return

    verdict = "**BEAT**" if bm.alpha_pct > 0 else "**TRAILED**"
    sign = "+" if bm.alpha_pct >= 0 else ""

    add(f"**vs {bm.label}** ({bm.scheme_name})")
    add("")
    add("| Fact | Value |")
    add("| --- | --- |")
    add(f"| Comparison window | {bm.start:%d-%b-%Y} to {bm.end:%d-%b-%Y}"
        f" ({_fmt(bm.years, '.1f')}y) |")
    add(f"| Fund CAGR over window | {_fmt(bm.fund_cagr_pct, '.1f')}% |")
    add(f"| Benchmark CAGR over window | {_fmt(bm.bench_cagr_pct, '.1f')}% |")
    add(f"| **Alpha (naive)** | {verdict} by **{sign}{bm.alpha_pct:.1f} pp/yr** |")
    add(f"| Beta | {_fmt(bm.beta, '.2f')} |")
    if bm.jensen_alpha_pct is not None:
        jsign = "+" if bm.jensen_alpha_pct >= 0 else ""
        jverdict = "still positive" if bm.jensen_alpha_pct > 0 else "negative"
        add(f"| **Jensen's Alpha** | {jverdict} at **{jsign}{bm.jensen_alpha_pct:.1f} pp/yr** "
            f"(alpha after correcting for beta {_fmt(bm.beta, '.2f')}) |")
    else:
        add("| Jensen's Alpha | n/a (insufficient overlap for a stable beta) |")
    add(f"| Rolling 12m windows won | {_fmt(bm.beat_rate_pct, '.0f')}% of"
        f" {bm.windows_compared} |")
    add(f"| Worst 12m vs benchmark | {_fmt(bm.worst_excess_12m_pct, '.1f')} pp |")
    add(f"| Best 12m vs benchmark | {_fmt(bm.best_excess_12m_pct, '.1f')} pp |")
    add("")
