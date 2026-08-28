"""Forward-looking scoring for small cap funds.

The deliberate choice here is to weight *structural* and *behavioural* factors
far above trailing returns.

Rationale, in order of evidence strength:

1. Capacity (AUM).  In small caps this is the binding constraint. SEBI requires
   65% of the portfolio in companies ranked 251st or lower by market cap. A
   fund running tens of thousands of crore cannot take a position that moves
   its own NAV without also moving the stock's price. Past a threshold the
   fund quietly becomes a mid cap fund wearing a small cap label, and its
   future return distribution converges on the index regardless of how good
   the manager is.

2. Cost.  The expense ratio is the only number in this entire model that is
   known in advance with certainty. It compounds against the investor every
   single year.

3. Churn.  Portfolio turnover is a direct read on whether the manager holds
   convictions or rents momentum. High churn also silently adds brokerage and
   impact cost that never appears in the expense ratio.

4. Downside behaviour.  How a manager acts in a drawdown is a more persistent
   trait than their return rank, and it is what actually determines whether an
   investor stays in the fund long enough to be paid.

5. Consistency.  The spread of overlapping rolling windows, not a single
   trailing number that is an artefact of its start date.

Trailing return is capped at a small weight on purpose. Equity fund return
persistence is close to zero across periods; ranking on it is ranking on noise.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .metrics import BenchmarkComparison, RiskProfile
from .sources import Fundamentals

# Benchmark comparison is REPORTED BUT NOT SCORED, on purpose.
#
# Alpha is a realised trailing return. Folding it into the score would
# contradict the premise of this entire module -- that return rank does not
# persist -- and would quietly turn a structural screen into a performance
# chase wearing a different label. The reader needs the number to decide
# whether active is worth paying for at all; the ranking should not move
# because of it.
#
# Weights must sum to 1.0; enforced in validate_weights().
DEFAULT_WEIGHTS: Dict[str, float] = {
    "capacity": 0.30,
    "cost": 0.20,
    "churn": 0.15,
    "downside": 0.20,
    "consistency": 0.10,
    "trailing_return": 0.05,
}


@dataclass
class Thresholds:
    """Hard filters applied before scoring. Each excludes a fund for a
    structural reason, not a performance one."""

    # Below this the fund is too young to have been tested by a real drawdown.
    min_years_history: float = 3.0
    # Below this, fund-closure and forced-liquidation risk outweigh nimbleness.
    min_aum_cr: float = 500.0
    # Above this a small cap mandate is not practically executable.
    max_aum_cr: float = 60000.0
    # A direct plan above this is uncompetitive on cost.
    max_expense_ratio: float = 1.20


@dataclass
class Scored:
    code: str
    name: str
    fundamentals: Fundamentals
    risk: RiskProfile
    components: Dict[str, float] = field(default_factory=dict)
    total: float = 0.0
    flags: List[str] = field(default_factory=list)
    rejected_because: List[str] = field(default_factory=list)
    benchmark: Optional[BenchmarkComparison] = None

    @property
    def qualified(self) -> bool:
        return not self.rejected_because

    @property
    def display_name(self) -> str:
        return self.fundamentals.display_name


def validate_weights(weights: Dict[str, float]) -> None:
    missing = set(DEFAULT_WEIGHTS) - set(weights)
    if missing:
        raise ValueError(f"missing weight keys: {sorted(missing)}")
    total = sum(weights.values())
    if abs(total - 1.0) > 1e-6:
        raise ValueError(f"weights must sum to 1.0, got {total:.4f}")


def _clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def _lerp(value: float, lo: float, hi: float, lo_score: float, hi_score: float) -> float:
    """Linear interpolate value in [lo,hi] onto [lo_score,hi_score]."""
    if hi == lo:
        return hi_score
    fraction = (value - lo) / (hi - lo)
    return _clamp(lo_score + fraction * (hi_score - lo_score))


# ------------------------------------------------------------------ components


def score_capacity(aum_cr: Optional[float]) -> Optional[float]:
    """Piecewise, because the penalty for size is not linear -- nothing much
    happens until the fund outgrows the liquidity of its own universe, and
    then it degrades fast."""
    if aum_cr is None:
        return None
    if aum_cr < 500:
        return 40.0          # nimble, but sub-scale carries its own risks
    if aum_cr <= 3000:
        return 100.0         # full freedom to act on genuine small caps
    if aum_cr <= 10000:
        return _lerp(aum_cr, 3000, 10000, 100, 80)
    if aum_cr <= 25000:
        return _lerp(aum_cr, 10000, 25000, 80, 50)
    if aum_cr <= 50000:
        return _lerp(aum_cr, 25000, 50000, 50, 20)
    return _lerp(aum_cr, 50000, 100000, 20, 0)


def score_cost(expense_ratio: Optional[float]) -> Optional[float]:
    """0.30% or better is best-in-class for a direct small cap plan;
    1.20% is where the drag stops being defensible."""
    if expense_ratio is None:
        return None
    if expense_ratio <= 0.30:
        return 100.0
    if expense_ratio >= 1.20:
        return 0.0
    return _lerp(expense_ratio, 0.30, 1.20, 100, 0)


def score_churn(turnover: Optional[float]) -> Optional[float]:
    """Turnover is a ratio: 0.20 means a fifth of the book changed in a year.

    Very low turnover is rewarded, but not infinitely -- a completely static
    book can also mean the manager is trapped in illiquid positions.
    """
    if turnover is None:
        return None
    if turnover <= 0.15:
        return 100.0
    if turnover >= 2.00:
        return 0.0
    return _lerp(turnover, 0.15, 2.00, 100, 0)


def score_downside(risk: RiskProfile) -> Optional[float]:
    """Blend of risk-adjusted return, drawdown depth, and recovery speed."""
    parts: List[float] = []

    if risk.sortino is not None:
        # Sortino 0 -> 0, 2.0 -> 100. Above 2 in small caps is exceptional.
        parts.append(_lerp(risk.sortino, 0.0, 2.0, 0, 100))

    if risk.max_drawdown_pct is not None:
        depth = abs(risk.max_drawdown_pct)
        # -25% or shallower is good for small caps; -60% is severe.
        parts.append(_lerp(depth, 25.0, 60.0, 100, 0))

    if risk.still_underwater:
        parts.append(0.0)
    elif risk.recovery_days is not None:
        # Back to high within a year is strong; three years is poor.
        parts.append(_lerp(risk.recovery_days, 250, 1100, 100, 0))

    if not parts:
        return None
    return sum(parts) / len(parts)


def score_consistency(risk: RiskProfile) -> Optional[float]:
    """How often the process worked, and how bad it got when it did not."""
    parts: List[float] = []

    if risk.rolling_12m_positive_rate is not None:
        # 60% of rolling years positive -> 0; 95% -> 100.
        parts.append(_lerp(risk.rolling_12m_positive_rate, 60.0, 95.0, 0, 100))

    if risk.worst_12m_pct is not None:
        # Worst rolling year of -50% -> 0; -10% -> 100.
        parts.append(_lerp(risk.worst_12m_pct, -50.0, -10.0, 0, 100))

    if not parts:
        return None
    return sum(parts) / len(parts)


def score_trailing(returns: Dict[str, float]) -> Optional[float]:
    """Intentionally small weight. Uses 5y over 1y because the longer window
    is marginally less noisy, not because it predicts anything reliably."""
    value = returns.get("year_5") or returns.get("year_3") or returns.get("year_1")
    if value is None:
        return None
    return _lerp(value, 5.0, 30.0, 0, 100)


# ------------------------------------------------------------------ assembly


def score_one(
    fundamentals: Fundamentals,
    risk: RiskProfile,
    thresholds: Thresholds,
    weights: Dict[str, float],
    benchmark: Optional[BenchmarkComparison] = None,
) -> Scored:
    result = Scored(
        code=fundamentals.code,
        name=fundamentals.name,
        fundamentals=fundamentals,
        risk=risk,
        benchmark=benchmark,
    )

    _apply_thresholds(result, fundamentals, risk, thresholds)

    raw = {
        "capacity": score_capacity(fundamentals.aum_cr),
        "cost": score_cost(fundamentals.expense_ratio),
        "churn": score_churn(fundamentals.portfolio_turnover),
        "downside": score_downside(risk),
        "consistency": score_consistency(risk),
        "trailing_return": score_trailing(fundamentals.returns),
    }

    # Renormalise over available components so a fund is not silently punished
    # for an upstream data gap -- but record the gap so the reader can see it.
    available = {k: v for k, v in raw.items() if v is not None}
    for key in raw:
        if raw[key] is None:
            result.flags.append(f"no data for {key}")

    if available:
        weight_sum = sum(weights[k] for k in available)
        result.total = sum(available[k] * weights[k] for k in available) / weight_sum
    result.components = {k: (v if v is not None else float("nan")) for k, v in raw.items()}

    _add_advisory_flags(result, fundamentals, risk)
    return result


def _apply_thresholds(
    result: Scored,
    fundamentals: Fundamentals,
    risk: RiskProfile,
    thresholds: Thresholds,
) -> None:
    years = risk.years_of_history
    if years is None:
        result.rejected_because.append("no usable NAV history")
    elif years < thresholds.min_years_history:
        result.rejected_because.append(
            f"only {years:.1f}y history, need {thresholds.min_years_history:.0f}y"
        )

    aum = fundamentals.aum_cr
    if aum is None:
        result.rejected_because.append("AUM not published")
    elif aum < thresholds.min_aum_cr:
        result.rejected_because.append(
            f"AUM Rs {aum:,.0f} Cr below floor {thresholds.min_aum_cr:,.0f} Cr"
        )
    elif aum > thresholds.max_aum_cr:
        result.rejected_because.append(
            f"AUM Rs {aum:,.0f} Cr above small cap capacity ceiling "
            f"{thresholds.max_aum_cr:,.0f} Cr"
        )

    expense = fundamentals.expense_ratio
    if expense is not None and expense > thresholds.max_expense_ratio:
        result.rejected_because.append(
            f"expense ratio {expense:.2f}% above {thresholds.max_expense_ratio:.2f}%"
        )


def _add_advisory_flags(
    result: Scored, fundamentals: Fundamentals, risk: RiskProfile
) -> None:
    """Non-disqualifying observations the reader still needs to see."""
    aum = fundamentals.aum_cr
    if aum is not None and aum > 25000:
        result.flags.append(
            f"AUM Rs {aum:,.0f} Cr - verify it still holds genuine small caps "
            f"and has not drifted to mid cap"
        )

    if fundamentals.portfolio_turnover is not None and fundamentals.portfolio_turnover > 1.0:
        result.flags.append(
            f"turnover {fundamentals.portfolio_turnover:.2f} - the book turns over "
            f"faster than once a year"
        )

    if risk.still_underwater:
        result.flags.append("has not recovered its previous NAV peak")

    if risk.years_of_history is not None and risk.years_of_history < 5:
        result.flags.append(
            f"{risk.years_of_history:.1f}y history - not tested across a full cycle"
        )

    _flag_history_gap(result, fundamentals, risk)
    _flag_benchmark(result)


def _flag_benchmark(result: Scored) -> None:
    """Say it plainly when the passive alternative won.

    This is the flag most likely to change a decision, so it is worded as a
    conclusion rather than a statistic.
    """
    bm = result.benchmark
    if bm is None or not bm.usable:
        return

    if bm.alpha_pct < 0:
        result.flags.append(
            f"TRAILS {bm.label} by {abs(bm.alpha_pct):.1f} pp/yr over the "
            f"{bm.years:.1f}y overlap - the index fund was the better holding"
        )
    elif bm.beat_rate_pct is not None and bm.beat_rate_pct < 50:
        result.flags.append(
            f"beat {bm.label} on CAGR (+{bm.alpha_pct:.1f} pp/yr) but won only "
            f"{bm.beat_rate_pct:.0f}% of rolling 12m windows - the edge is "
            f"concentrated in a few periods, not repeated"
        )


def _flag_history_gap(
    result: Scored, fundamentals: Fundamentals, risk: RiskProfile
) -> None:
    """Catch the case where the NAV series is much shorter than the fund's
    stated age.

    This usually means a scheme merger, a category reclassification, or an
    ISIN change -- and it matters, because every drawdown and consistency
    number above was computed only over the shorter series. Reporting those
    against a fund advertised as decades old would overstate confidence.
    """
    if risk.years_of_history is None or not fundamentals.start_date:
        return

    try:
        launch_year = int(fundamentals.start_date[:4])
    except (ValueError, TypeError):
        return

    import datetime as _dt

    stated_years = _dt.date.today().year - launch_year
    if stated_years - risk.years_of_history > 2.0:
        result.flags.append(
            f"NAV series covers only {risk.years_of_history:.1f}y but the fund "
            f"dates to {launch_year} - likely a merger, ISIN change or "
            f"reclassification, so risk stats above cover the shorter period only"
        )


def rank(
    scored: List[Scored], *, qualified_only: bool = True
) -> List[Scored]:
    pool = [s for s in scored if s.qualified] if qualified_only else list(scored)
    return sorted(pool, key=lambda s: s.total, reverse=True)
