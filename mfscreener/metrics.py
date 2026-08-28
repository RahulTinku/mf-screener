"""Risk and behaviour metrics derived from a NAV series.

These describe how a manager *behaves*, not how much they made. Behaviour
persists across regimes far better than return rank does, which is the whole
reason this module exists instead of a trailing-return sort.
"""
from __future__ import annotations

import datetime as dt
import math
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

# Trading days, not calendar days -- NAV is only published on business days.
TRADING_DAYS_YEAR = 250

# Rough Indian risk-free rate, used by Sortino, Sharpe and Jensen's alpha.
# The exact figure moves each ratio's value but not the ranking between
# funds -- kept as one constant so the three ratios never drift apart.
RISK_FREE_RATE_PCT = 6.0


@dataclass
class RiskProfile:
    max_drawdown_pct: Optional[float] = None
    recovery_days: Optional[int] = None
    still_underwater: bool = False
    downside_deviation_pct: Optional[float] = None
    sortino: Optional[float] = None
    # Total (not just downside) annualised volatility and its Sharpe ratio.
    # Kept alongside Sortino, not instead of it -- see _fill_sharpe.
    std_dev_pct: Optional[float] = None
    sharpe: Optional[float] = None
    worst_12m_pct: Optional[float] = None
    best_12m_pct: Optional[float] = None
    rolling_12m_positive_rate: Optional[float] = None
    rolling_windows: int = 0
    years_of_history: Optional[float] = None
    cagr_pct: Optional[float] = None


def _parse(date_str: str) -> Optional[dt.date]:
    try:
        return dt.datetime.strptime(date_str, "%d-%m-%Y").date()
    except (ValueError, TypeError):
        return None


def to_ascending(series: Sequence[Tuple[str, float]]) -> List[Tuple[dt.date, float]]:
    """MFAPI returns newest-first with occasional unparseable rows."""
    parsed = []
    for date_str, nav in series:
        date = _parse(date_str)
        if date is not None:
            parsed.append((date, nav))
    parsed.sort(key=lambda row: row[0])
    return parsed


def common_start(
    all_series: Sequence[Sequence[Tuple[str, float]]], *, min_years: float
) -> Optional[dt.date]:
    """Latest start date shared by every fund with at least ``min_years``.

    Funds too young to reach ``min_years`` are ignored when picking the date,
    otherwise a single recent launch would collapse the window for everyone.
    """
    today = dt.date.today()
    starts = []
    for series in all_series:
        points = to_ascending(series)
        if not points:
            continue
        first = points[0][0]
        if (today - first).days / 365.25 >= min_years:
            starts.append(first)
    return max(starts) if starts else None


def compute(
    series: Sequence[Tuple[str, float]], *, since: Optional[dt.date] = None
) -> RiskProfile:
    """Risk statistics for a NAV series, optionally restricted to a window.

    ``since`` exists to remove period bias. Comparing a fund launched in 2013
    against one launched in 2020 on full history is not a like-for-like test:
    the older fund's drawdown includes crashes the younger one was never
    exposed to. Passing a common start date measures every fund over the same
    market conditions.

    The tradeoff is that surviving an extra cycle is itself information, so
    the windowed view should complement the full-history view, not replace it.
    """
    points = to_ascending(series)
    if since is not None:
        points = [(date, nav) for date, nav in points if date >= since]
    if len(points) < TRADING_DAYS_YEAR:
        # Less than a year of history cannot support any of these statistics.
        return RiskProfile()

    navs = [nav for _, nav in points]
    dates = [date for date, _ in points]

    profile = RiskProfile()
    profile.years_of_history = (dates[-1] - dates[0]).days / 365.25
    profile.cagr_pct = _cagr(navs[0], navs[-1], profile.years_of_history)

    _fill_drawdown(profile, dates, navs)
    _fill_downside(profile, navs)
    _fill_rolling(profile, navs)
    return profile


def _cagr(first: float, last: float, years: Optional[float]) -> Optional[float]:
    if not years or years <= 0 or first <= 0:
        return None
    return ((last / first) ** (1.0 / years) - 1.0) * 100.0


def _fill_drawdown(
    profile: RiskProfile, dates: Sequence[dt.date], navs: Sequence[float]
) -> None:
    """Deepest peak-to-trough fall, and how long it took to make it back.

    Recovery time matters more than depth for a SIP investor: a fund that
    falls 40% and recovers in 8 months is a very different holding from one
    that falls 35% and takes 4 years.
    """
    peak = navs[0]
    peak_index = 0
    worst = 0.0
    worst_peak_index = 0
    trough_index = 0

    for i, nav in enumerate(navs):
        if nav > peak:
            peak = nav
            peak_index = i
        drawdown = (nav / peak - 1.0) * 100.0
        if drawdown < worst:
            worst = drawdown
            worst_peak_index = peak_index
            trough_index = i

    profile.max_drawdown_pct = worst
    if worst == 0.0:
        return

    peak_nav = navs[worst_peak_index]
    for i in range(trough_index, len(navs)):
        if navs[i] >= peak_nav:
            profile.recovery_days = (dates[i] - dates[worst_peak_index]).days
            return
    profile.still_underwater = True


def _fill_downside(profile: RiskProfile, navs: Sequence[float]) -> None:
    """Sortino AND Sharpe, deliberately both.

    Sortino remains the metric this module treats as primary elsewhere --
    upside volatility is not a risk an investor wants penalised, and small
    caps are violently upside-skewed. Sharpe is added alongside it, not
    instead of it, because fund factsheets and most published comparisons
    quote Sharpe, so having it here lets a reader sanity-check this tool's
    numbers without recomputing anything. Sharpe is never scored anywhere in
    this codebase, for the same reason Sortino was chosen over it originally.
    """
    returns = [
        navs[i] / navs[i - 1] - 1.0
        for i in range(1, len(navs))
        if navs[i - 1] > 0
    ]
    if not returns:
        return

    _fill_sortino(profile, returns)
    _fill_sharpe(profile, returns)


def _fill_sortino(profile: RiskProfile, returns: Sequence[float]) -> None:
    negatives = [r for r in returns if r < 0]
    if not negatives:
        return

    downside_dev = math.sqrt(sum(r * r for r in negatives) / len(returns))
    annual_downside = downside_dev * math.sqrt(TRADING_DAYS_YEAR) * 100.0
    profile.downside_deviation_pct = annual_downside

    if annual_downside > 0 and profile.cagr_pct is not None:
        profile.sortino = (profile.cagr_pct - RISK_FREE_RATE_PCT) / annual_downside


def _fill_sharpe(profile: RiskProfile, returns: Sequence[float]) -> None:
    """Total (not just downside) volatility. See _fill_downside for why this
    exists alongside Sortino rather than replacing it."""
    if len(returns) < 2:
        return

    mean_return = sum(returns) / len(returns)
    variance = sum((r - mean_return) ** 2 for r in returns) / (len(returns) - 1)
    annual_std = math.sqrt(variance) * math.sqrt(TRADING_DAYS_YEAR) * 100.0
    profile.std_dev_pct = annual_std

    if annual_std > 0 and profile.cagr_pct is not None:
        profile.sharpe = (profile.cagr_pct - RISK_FREE_RATE_PCT) / annual_std


# ---------------------------------------------------------------- benchmark


@dataclass
class BenchmarkComparison:
    """Fund versus its passive alternative, measured only where both existed."""

    label: str = ""
    scheme_name: str = ""
    scheme_code: str = ""
    start: Optional[dt.date] = None
    end: Optional[dt.date] = None
    years: Optional[float] = None
    fund_cagr_pct: Optional[float] = None
    bench_cagr_pct: Optional[float] = None
    alpha_pct: Optional[float] = None
    beat_rate_pct: Optional[float] = None
    windows_compared: int = 0
    worst_excess_12m_pct: Optional[float] = None
    best_excess_12m_pct: Optional[float] = None
    # CAPM-based, computed over the same shared window as alpha_pct. beta is
    # the fund's daily-return sensitivity to the benchmark; jensen_alpha_pct
    # is what alpha_pct still is after correcting for that sensitivity -- a
    # fund that simply carries more market risk than its benchmark should
    # beat it, and jensen_alpha_pct is the part of alpha_pct that is not
    # explained by that. See _fill_capm for the single-factor-model caveats.
    beta: Optional[float] = None
    jensen_alpha_pct: Optional[float] = None

    @property
    def usable(self) -> bool:
        return self.alpha_pct is not None


def compare(
    fund_series: Sequence[Tuple[str, float]],
    bench_series: Sequence[Tuple[str, float]],
    *,
    since: Optional[dt.date] = None,
    label: str = "",
    scheme_name: str = "",
    scheme_code: str = "",
) -> BenchmarkComparison:
    """Alpha and beat rate over the period both series actually cover.

    Two things this deliberately does not do:

    * It does not reuse the fund's headline CAGR. Index funds are younger than
      most active funds, so the overlap is usually shorter than the fund's own
      history. Subtracting a benchmark CAGR measured over 5 years from a fund
      CAGR measured over 7 is not alpha, it is an artefact. Both numbers here
      are recomputed over the same intersected dates.

    * It does not extrapolate across missing days. Dates are intersected, not
      forward-filled, so a gap in either series removes that day from both
      rather than inventing a NAV.

    ``beat_rate_pct`` matters more than ``alpha_pct``. A single point-to-point
    alpha is one draw from a distribution and is dominated by its start date.
    The share of overlapping 12-month windows the fund won describes how often
    the outperformance actually repeated.
    """
    result = BenchmarkComparison(
        label=label, scheme_name=scheme_name, scheme_code=scheme_code
    )

    bench_by_date = {date: nav for date, nav in to_ascending(bench_series)}
    if not bench_by_date:
        return result

    aligned = [
        (date, fund_nav, bench_by_date[date])
        for date, fund_nav in to_ascending(fund_series)
        if date in bench_by_date and (since is None or date >= since)
    ]
    if len(aligned) < TRADING_DAYS_YEAR:
        return result

    dates = [row[0] for row in aligned]
    fund_navs = [row[1] for row in aligned]
    bench_navs = [row[2] for row in aligned]

    result.start = dates[0]
    result.end = dates[-1]
    result.years = (dates[-1] - dates[0]).days / 365.25
    result.fund_cagr_pct = _cagr(fund_navs[0], fund_navs[-1], result.years)
    result.bench_cagr_pct = _cagr(bench_navs[0], bench_navs[-1], result.years)

    if result.fund_cagr_pct is not None and result.bench_cagr_pct is not None:
        result.alpha_pct = result.fund_cagr_pct - result.bench_cagr_pct

    _fill_excess(result, fund_navs, bench_navs)
    _fill_capm(result, fund_navs, bench_navs)
    return result


def _fill_capm(
    result: BenchmarkComparison,
    fund_navs: Sequence[float],
    bench_navs: Sequence[float],
) -> None:
    """Beta and Jensen's alpha over the same aligned window as alpha_pct.

    Beta is the fund's daily-return sensitivity to the benchmark:
    cov(fund, bench) / var(bench). Jensen's alpha then asks a stricter
    question than alpha_pct does -- not "did the fund beat the benchmark"
    but "did it beat what a mechanically-leveraged tracker with the same
    beta would have produced". A fund with beta 1.3 *should* out-CAGR its
    benchmark in a rising market; that is leverage, not skill, and
    alpha_pct alone cannot tell the two apart.

    This is a single-factor (CAPM) model. It cannot see size or value factor
    tilts, which explain a meaningful share of small/mid-cap "alpha" without
    any stock-picking skill involved. Treat this as a sharper trailing-return
    lens, not proof of manager skill.
    """
    if result.fund_cagr_pct is None or result.bench_cagr_pct is None:
        return

    fund_returns = [
        fund_navs[i] / fund_navs[i - 1] - 1.0
        for i in range(1, len(fund_navs))
        if fund_navs[i - 1] > 0
    ]
    bench_returns = [
        bench_navs[i] / bench_navs[i - 1] - 1.0
        for i in range(1, len(bench_navs))
        if bench_navs[i - 1] > 0
    ]
    if len(fund_returns) != len(bench_returns) or len(fund_returns) < 2:
        return

    bench_mean = sum(bench_returns) / len(bench_returns)
    fund_mean = sum(fund_returns) / len(fund_returns)
    bench_variance = sum((b - bench_mean) ** 2 for b in bench_returns) / len(bench_returns)
    if bench_variance == 0:
        # A flat or non-moving benchmark -- beta is undefined, not zero.
        return

    covariance = sum(
        (f - fund_mean) * (b - bench_mean)
        for f, b in zip(fund_returns, bench_returns)
    ) / len(bench_returns)

    result.beta = covariance / bench_variance

    expected_return_pct = RISK_FREE_RATE_PCT + result.beta * (
        result.bench_cagr_pct - RISK_FREE_RATE_PCT
    )
    result.jensen_alpha_pct = result.fund_cagr_pct - expected_return_pct
    return result


def _fill_excess(
    result: BenchmarkComparison,
    fund_navs: Sequence[float],
    bench_navs: Sequence[float],
) -> None:
    """Distribution of 12-month excess return, on the same stride as _fill_rolling."""
    window = TRADING_DAYS_YEAR
    if len(fund_navs) <= window:
        return

    stride = 5
    excess = []
    for i in range(0, len(fund_navs) - window, stride):
        if fund_navs[i] <= 0 or bench_navs[i] <= 0:
            continue
        fund_ret = (fund_navs[i + window] / fund_navs[i] - 1.0) * 100.0
        bench_ret = (bench_navs[i + window] / bench_navs[i] - 1.0) * 100.0
        excess.append(fund_ret - bench_ret)

    if not excess:
        return

    result.windows_compared = len(excess)
    result.worst_excess_12m_pct = min(excess)
    result.best_excess_12m_pct = max(excess)
    result.beat_rate_pct = sum(1 for e in excess if e > 0) / len(excess) * 100.0


def _fill_rolling(profile: RiskProfile, navs: Sequence[float]) -> None:
    """Every overlapping 12-month window, not the single trailing one.

    A point-to-point 3-year number is an accident of its start date. The
    distribution of all 12-month windows shows whether the process repeats.
    """
    window = TRADING_DAYS_YEAR
    if len(navs) <= window:
        return

    # Weekly stride: daily overlap adds no information and is 5x the work.
    stride = 5
    windows = [
        (navs[i + window] / navs[i] - 1.0) * 100.0
        for i in range(0, len(navs) - window, stride)
        if navs[i] > 0
    ]
    if not windows:
        return

    profile.rolling_windows = len(windows)
    profile.worst_12m_pct = min(windows)
    profile.best_12m_pct = max(windows)
    profile.rolling_12m_positive_rate = (
        sum(1 for w in windows if w > 0) / len(windows) * 100.0
    )
