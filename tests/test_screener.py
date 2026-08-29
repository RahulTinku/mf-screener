"""Behavioural tests for the fund screener.

Each test asserts a decision the screener must get right for an investor,
not that a function was called.
"""
from __future__ import annotations

import datetime as dt

import pytest

from mfscreener import metrics
from mfscreener.scoring import (
    DEFAULT_WEIGHTS,
    Thresholds,
    rank,
    score_capacity,
    score_churn,
    score_cost,
    score_one,
    validate_weights,
)
from mfscreener.sources import AUM_UNITS_PER_CRORE, Fundamentals


def _series(navs, start=dt.date(2015, 1, 1)):
    """Build an MFAPI-shaped (newest-first, dd-mm-yyyy) series from a NAV list."""
    rows = []
    for i, nav in enumerate(navs):
        date = start + dt.timedelta(days=i)
        rows.append((date.strftime("%d-%m-%Y"), float(nav)))
    return list(reversed(rows))


# --------------------------------------------------------------- AUM handling


def test_aum_converts_to_crore_using_documented_unit():
    fund = Fundamentals(code="X", name="X", aum_raw=789567.0)
    assert fund.aum_cr == pytest.approx(78956.7)
    assert AUM_UNITS_PER_CRORE == 10.0


def test_missing_aum_stays_missing_rather_than_becoming_zero():
    """A data gap must not be silently scored as a nimble, tiny fund."""
    fund = Fundamentals(code="X", name="X", aum_raw=None)
    assert fund.aum_cr is None
    assert score_capacity(None) is None


# ------------------------------------------------------------ capacity scoring


def test_bloated_small_cap_scores_far_below_a_nimble_one():
    """The core thesis: size destroys executable small cap alpha."""
    nimble = score_capacity(2_500)
    heavy = score_capacity(30_000)
    bloated = score_capacity(80_000)

    assert nimble > heavy > bloated
    assert nimble == 100.0
    assert bloated < 20.0


def test_sub_scale_fund_is_not_rewarded_for_being_tiny():
    """Below the floor, nimbleness is outweighed by closure risk."""
    assert score_capacity(200) < score_capacity(2_500)


# --------------------------------------------------------------- cost scoring


def test_cheaper_fund_always_scores_better_on_cost():
    assert score_cost(0.30) == 100.0
    assert score_cost(0.45) > score_cost(0.85)
    assert score_cost(1.20) == 0.0


def test_churn_penalises_a_book_that_turns_over_repeatedly():
    assert score_churn(0.10) == 100.0
    assert score_churn(0.20) > score_churn(1.25)


# ------------------------------------------------------------ drawdown metrics


def test_drawdown_depth_and_recovery_are_measured_from_the_prior_peak():
    # Rise 100 -> 200, fall to 100 (-50%), recover past 200.
    navs = list(range(100, 201)) + list(range(199, 99, -1)) + list(range(100, 220))
    profile = metrics.compute(_series(navs))

    assert profile.max_drawdown_pct == pytest.approx(-50.0, abs=1.0)
    assert profile.still_underwater is False
    assert profile.recovery_days is not None and profile.recovery_days > 0


def test_a_fund_that_never_regained_its_peak_is_marked_underwater():
    navs = list(range(100, 201)) + list(range(199, 99, -1)) + [100] * 200
    profile = metrics.compute(_series(navs))

    assert profile.still_underwater is True
    assert profile.recovery_days is None


def test_monotonic_riser_has_no_drawdown_and_positive_rolling_windows():
    navs = [100 * (1.0004 ** i) for i in range(900)]
    profile = metrics.compute(_series(navs))

    assert profile.max_drawdown_pct == pytest.approx(0.0, abs=0.01)
    assert profile.rolling_12m_positive_rate == pytest.approx(100.0)
    assert profile.worst_12m_pct > 0


def test_series_shorter_than_a_year_yields_no_statistics():
    """Refusing to compute is correct; a 6-month Sortino would be noise."""
    profile = metrics.compute(_series([100 + i for i in range(120)]))

    assert profile.years_of_history is None
    assert profile.sortino is None
    assert profile.max_drawdown_pct is None


# ------------------------------------------------------------ threshold gating


def _fund(**kw):
    base = dict(
        code="T", name="Test Fund", short_name="Test Fund",
        expense_ratio=0.50, aum_raw=50_000.0, portfolio_turnover=0.30,
        start_date="2016-01-01",
    )
    base.update(kw)
    return Fundamentals(**base)


def _healthy_risk():
    navs = [100 * (1.0003 ** i) for i in range(1600)]
    return metrics.compute(_series(navs))


def test_fund_over_the_capacity_ceiling_is_excluded_with_a_stated_reason():
    over = _fund(aum_raw=800_000.0)  # Rs 80,000 Cr
    result = score_one(over, _healthy_risk(), Thresholds(), DEFAULT_WEIGHTS)

    assert not result.qualified
    assert any("capacity ceiling" in r for r in result.rejected_because)


def test_expensive_fund_is_excluded_even_with_a_good_record():
    pricey = _fund(expense_ratio=1.44)
    result = score_one(pricey, _healthy_risk(), Thresholds(), DEFAULT_WEIGHTS)

    assert not result.qualified
    assert any("expense ratio" in r for r in result.rejected_because)


def test_fund_without_enough_history_is_excluded():
    short = metrics.compute(_series([100 + i * 0.1 for i in range(400)]))
    result = score_one(_fund(), short, Thresholds(), DEFAULT_WEIGHTS)

    assert not result.qualified
    assert any("history" in r for r in result.rejected_because)


def test_healthy_fund_inside_all_bands_qualifies():
    result = score_one(_fund(), _healthy_risk(), Thresholds(), DEFAULT_WEIGHTS)

    assert result.qualified
    assert 0 < result.total <= 100


# ----------------------------------------------------------- missing-data path


def test_missing_component_renormalises_instead_of_scoring_zero():
    """A fund with an upstream gap must not be pushed down the ranking as if
    it had scored zero on that factor -- but the gap must be visible."""
    complete = score_one(_fund(), _healthy_risk(), Thresholds(), DEFAULT_WEIGHTS)
    gapped = score_one(
        _fund(portfolio_turnover=None), _healthy_risk(), Thresholds(), DEFAULT_WEIGHTS
    )

    assert any("churn" in f for f in gapped.flags)
    # Without renormalisation the missing 15% weight would drag the total to
    # roughly 85% of its true value.
    assert gapped.total > complete.total * 0.9


# ------------------------------------------------------------- data integrity


def test_history_much_shorter_than_stated_age_is_flagged():
    """Merged or reclassified schemes must not present short-series risk stats
    as though they covered the fund's full advertised life."""
    old_on_paper = _fund(start_date="2014-05-12")
    three_years = metrics.compute(_series([100 * (1.0003 ** i) for i in range(950)]))

    result = score_one(old_on_paper, three_years, Thresholds(min_years_history=2.0),
                       DEFAULT_WEIGHTS)

    assert any("NAV series covers only" in f for f in result.flags)


def test_weights_must_sum_to_one():
    validate_weights(DEFAULT_WEIGHTS)
    with pytest.raises(ValueError):
        validate_weights({**DEFAULT_WEIGHTS, "cost": 0.9})


# -------------------------------------------------------------------- ranking


def test_ranking_orders_by_score_and_drops_excluded_funds():
    risk = _healthy_risk()
    good = score_one(_fund(aum_raw=25_000.0, expense_ratio=0.35), risk,
                     Thresholds(), DEFAULT_WEIGHTS)
    worse = score_one(_fund(aum_raw=450_000.0, expense_ratio=1.10), risk,
                      Thresholds(), DEFAULT_WEIGHTS)
    excluded = score_one(_fund(expense_ratio=2.0), risk,
                         Thresholds(), DEFAULT_WEIGHTS)

    ranked = rank([worse, excluded, good])

    assert [r.code for r in ranked]  # non-empty
    assert excluded not in ranked
    assert ranked[0].total >= ranked[-1].total
    assert ranked[0] is good


# --------------------------------------------------------------- period bias


def test_common_window_removes_penalty_for_surviving_an_earlier_crash():
    """An older fund must not score worse purely because its history includes
    a crash a younger fund was never exposed to."""
    old_crash = [100 * (1.0004 ** i) for i in range(300)]
    old_crash += [old_crash[-1] * (1 - 0.5 * i / 200) for i in range(200)]   # -50%
    calm = [old_crash[-1] * (1.0004 ** i) for i in range(1200)]
    veteran = _series(old_crash + calm)

    full = metrics.compute(veteran)
    cutoff = metrics.to_ascending(veteran)[500][0]   # start after the crash
    windowed = metrics.compute(veteran, since=cutoff)

    assert full.max_drawdown_pct < -40
    assert windowed.max_drawdown_pct > full.max_drawdown_pct
    assert windowed.years_of_history < full.years_of_history


def test_common_start_ignores_funds_too_young_to_matter():
    """One recent launch must not collapse the comparison window for all."""
    old = _series([100 + i for i in range(1500)], start=dt.date(2015, 1, 1))
    mid = _series([100 + i for i in range(1100)], start=dt.date(2018, 1, 1))
    infant = _series([100 + i for i in range(300)], start=dt.date(2025, 6, 1))

    start = metrics.common_start([old, mid, infant], min_years=3.0)

    assert start == dt.date(2018, 1, 1)


def test_common_start_returns_none_when_nothing_is_old_enough():
    infant = _series([100 + i for i in range(300)], start=dt.date(2025, 6, 1))
    assert metrics.common_start([infant], min_years=10.0) is None


# --------------------------------------------------------- benchmark comparison


def test_alpha_is_measured_only_where_both_series_exist():
    """Index funds are younger than most active funds. Comparing a 7-year fund
    CAGR against a 5-year benchmark CAGR is an artefact, not alpha."""
    fund = _series([100 * (1.0004 ** i) for i in range(2500)],
                   start=dt.date(2018, 1, 1))
    bench = _series([100 * (1.0004 ** i) for i in range(800)],
                    start=dt.date(2022, 1, 1))

    result = metrics.compare(fund, bench)

    assert result.start == dt.date(2022, 1, 1)
    # The window is the overlap, not the fund's own ~6.8 years of history.
    assert result.years < 3.0
    # Identical daily growth over the shared window means zero alpha, even
    # though the fund is three times older than the index fund.
    assert result.alpha_pct == pytest.approx(0.0, abs=0.05)


def test_outperforming_fund_shows_positive_alpha_and_high_beat_rate():
    fund = _series([100 * (1.0006 ** i) for i in range(1000)])
    bench = _series([100 * (1.0003 ** i) for i in range(1000)])

    result = metrics.compare(fund, bench, label="Nifty Smallcap 250")

    assert result.alpha_pct > 0
    assert result.fund_cagr_pct > result.bench_cagr_pct
    assert result.beat_rate_pct == pytest.approx(100.0)
    assert result.label == "Nifty Smallcap 250"


def test_underperforming_fund_is_flagged_as_trailing_the_index():
    """The flag a reader must not be able to miss."""
    fund = _series([100 * (1.0001 ** i) for i in range(1000)])
    bench = _series([100 * (1.0005 ** i) for i in range(1000)])
    comparison = metrics.compare(fund, bench, label="Nifty Smallcap 250")

    scored = score_one(
        Fundamentals(code="X", name="Laggard", aum_raw=50_000.0,
                     expense_ratio=0.50, portfolio_turnover=0.30),
        metrics.compute(fund),
        Thresholds(),
        DEFAULT_WEIGHTS,
        benchmark=comparison,
    )

    assert comparison.alpha_pct < 0
    assert comparison.beat_rate_pct == pytest.approx(0.0)
    assert any("TRAILS Nifty Smallcap 250" in f for f in scored.flags)


def test_alpha_does_not_change_the_score():
    """Alpha is a trailing return. Letting it move the ranking would turn a
    structural screen into a performance chase."""
    navs = [100 * (1.0004 ** i) for i in range(1000)]
    fund = _series(navs)
    risk = metrics.compute(fund)
    fundamentals = Fundamentals(code="X", name="X", aum_raw=50_000.0,
                                expense_ratio=0.50, portfolio_turnover=0.30)

    winner = metrics.compare(fund, _series([100 * (1.0001 ** i) for i in range(1000)]))
    loser = metrics.compare(fund, _series([100 * (1.0009 ** i) for i in range(1000)]))

    with_winner = score_one(fundamentals, risk, Thresholds(), DEFAULT_WEIGHTS,
                            benchmark=winner)
    with_loser = score_one(fundamentals, risk, Thresholds(), DEFAULT_WEIGHTS,
                           benchmark=loser)

    assert winner.alpha_pct > 0 > loser.alpha_pct
    assert with_winner.total == pytest.approx(with_loser.total)


def test_beat_rate_exposes_alpha_that_came_from_one_lucky_stretch():
    """A fund can win on CAGR while losing most 12-month windows. That is the
    case the Beat % column exists to catch."""
    # One violent 60-day spike, then persistent slight underperformance.
    fund_navs = [100.0]
    for i in range(1200):
        if 300 <= i < 360:
            fund_navs.append(fund_navs[-1] * 1.012)
        else:
            fund_navs.append(fund_navs[-1] * 1.00005)
    bench_navs = [100 * (1.0003 ** i) for i in range(1201)]

    result = metrics.compare(_series(fund_navs), _series(bench_navs))

    assert result.alpha_pct > 0
    assert result.beat_rate_pct < 50


def test_no_overlap_yields_unusable_comparison_rather_than_a_wrong_number():
    fund = _series([100 + i for i in range(400)], start=dt.date(2015, 1, 1))
    bench = _series([100 + i for i in range(400)], start=dt.date(2024, 1, 1))

    result = metrics.compare(fund, bench, label="Nifty 500")

    assert not result.usable
    assert result.alpha_pct is None
    assert result.label == "Nifty 500"


def test_short_benchmark_overlap_is_warned_about_not_presented_as_evidence():
    """A 2-year alpha next to 6-year risk stats is the feature's worst failure
    mode. The report must say so rather than let the column speak."""
    from mfscreener.report import render

    fund = _series([100 * (1.0004 ** i) for i in range(2800)],
                   start=dt.date(2019, 1, 1))
    bench = _series([100 * (1.0003 ** i) for i in range(500)],
                    start=dt.date(2024, 6, 1))
    comparison = metrics.compare(fund, bench, label="Nifty 500",
                                 scheme_name="Axis Nifty 500 Index Fund",
                                 scheme_code="152731")
    scored = score_one(
        Fundamentals(code="X", name="Young Bench", aum_raw=30_000.0,
                     expense_ratio=0.50, portfolio_turnover=0.30),
        metrics.compute(fund),
        Thresholds(),
        DEFAULT_WEIGHTS,
        benchmark=comparison,
    )

    out = render([scored], [], category="Flexi Cap Fund", weights=DEFAULT_WEIGHTS,
                 thresholds=Thresholds(), top_n=5)

    assert comparison.years < 3.0
    assert "benchmark overlap is only" in out
    assert "descriptive, not" in out


def test_long_benchmark_overlap_carries_no_short_window_warning():
    from mfscreener.report import render

    fund = _series([100 * (1.0004 ** i) for i in range(2000)],
                   start=dt.date(2019, 1, 1))
    bench = _series([100 * (1.0003 ** i) for i in range(2000)],
                    start=dt.date(2019, 1, 1))
    comparison = metrics.compare(fund, bench, label="Nifty Smallcap 250",
                                 scheme_name="Nippon India Nifty Smallcap 250 Index Fund",
                                 scheme_code="148519")
    scored = score_one(
        Fundamentals(code="X", name="Good Bench", aum_raw=30_000.0,
                     expense_ratio=0.50, portfolio_turnover=0.30),
        metrics.compute(fund),
        Thresholds(),
        DEFAULT_WEIGHTS,
        benchmark=comparison,
    )

    out = render([scored], [], category="Small Cap Fund", weights=DEFAULT_WEIGHTS,
                 thresholds=Thresholds(), top_n=5)

    assert comparison.years > 5.0
    assert "benchmark overlap is only" not in out
    assert "Nippon India Nifty Smallcap 250 Index Fund" in out


def test_report_renders_without_a_benchmark_at_all():
    """--no-benchmark and unresolvable specs must not break rendering."""
    from mfscreener.report import render

    fund = _series([100 * (1.0004 ** i) for i in range(1000)])
    scored = score_one(
        Fundamentals(code="X", name="No Bench", aum_raw=30_000.0,
                     expense_ratio=0.50, portfolio_turnover=0.30),
        metrics.compute(fund),
        Thresholds(),
        DEFAULT_WEIGHTS,
    )

    out = render([scored], [], category="Small Cap Fund", weights=DEFAULT_WEIGHTS,
                 thresholds=Thresholds(), top_n=5)

    assert "none resolved" in out
    assert "Alpha pp" not in out


# --------------------------------------------------------- Sharpe and Sortino


def test_sharpe_and_sortino_diverge_on_an_upside_skewed_series():
    """A series with real volatility but no down days at all: Sortino has
    nothing to divide by (no negative returns exist), while Sharpe -- which
    counts every wiggle, including the upside ones -- is well-defined. This
    is the exact asymmetry the module chose Sortino to avoid."""
    navs = [100.0]
    for i in range(1300):
        r = 0.02 if i % 50 == 0 else 0.0006
        navs.append(navs[-1] * (1 + r))
    profile = metrics.compute(_series(navs))

    assert profile.sortino is None
    assert profile.sharpe is not None
    assert profile.sharpe > 0
    assert profile.std_dev_pct is not None


def test_sharpe_is_none_below_two_return_observations():
    profile = metrics.RiskProfile(cagr_pct=10.0)
    metrics._fill_sharpe(profile, [0.001])
    assert profile.sharpe is None
    assert profile.std_dev_pct is None


# ----------------------------------------------------- beta and Jensen's alpha


def _synthetic_returns(n, seed=42, lo=-0.01, hi=0.012):
    import random

    rng = random.Random(seed)
    return [rng.uniform(lo, hi) for _ in range(n)]


def _navs_from_returns(returns, start=100.0):
    navs = [start]
    for r in returns:
        navs.append(navs[-1] * (1 + r))
    return navs


def test_beta_recovers_a_known_linear_relationship():
    """Fund returns are exactly 2x benchmark returns every day. Beta must
    resolve to 2.0 regardless of the noise shape, because beta is a linear
    fit and this relationship is exactly linear by construction."""
    bench_returns = _synthetic_returns(1200)
    fund_returns = [2 * r for r in bench_returns]

    fund = _series(_navs_from_returns(fund_returns))
    bench = _series(_navs_from_returns(bench_returns))

    result = metrics.compare(fund, bench, label="Test Index")

    assert result.beta == pytest.approx(2.0, abs=1e-6)


def test_jensen_alpha_strips_out_leverage_that_naive_alpha_rewards():
    """A fund that is just a 2x-leveraged clone of its benchmark should show
    large naive alpha (it out-CAGRs in a rising market) but Jensen's alpha,
    which corrects for that same beta, must be substantially smaller -- the
    whole point of the metric is to not confuse leverage with skill."""
    bench_returns = _synthetic_returns(1200)
    fund_returns = [2 * r for r in bench_returns]

    fund = _series(_navs_from_returns(fund_returns))
    bench = _series(_navs_from_returns(bench_returns))

    result = metrics.compare(fund, bench, label="Test Index")

    assert result.alpha_pct > 0
    assert result.jensen_alpha_pct is not None
    assert result.jensen_alpha_pct < result.alpha_pct


def test_identical_fund_and_benchmark_has_beta_one_and_zero_jensen_alpha():
    returns = _synthetic_returns(1200)
    series_ = _series(_navs_from_returns(returns))

    result = metrics.compare(series_, series_)

    assert result.beta == pytest.approx(1.0, abs=1e-9)
    assert result.jensen_alpha_pct == pytest.approx(0.0, abs=1e-9)


def test_flat_benchmark_leaves_beta_and_jensen_alpha_undefined():
    """A non-moving benchmark has zero variance -- beta is undefined, not
    zero, and must not be silently reported as 0.0."""
    fund = _series([100 * (1.0004 ** i) for i in range(1200)])
    flat_bench = _series([100.0] * 1200)

    result = metrics.compare(fund, flat_bench)

    assert result.beta is None
    assert result.jensen_alpha_pct is None


def test_jensen_alpha_and_beta_do_not_change_the_score():
    """Same discipline as alpha_pct: risk-adjusted or not, a trailing-return
    metric must never move the structural ranking."""
    navs = [100 * (1.0004 ** i) for i in range(1000)]
    fund = _series(navs)
    risk = metrics.compute(fund)
    fundamentals = Fundamentals(code="X", name="X", aum_raw=50_000.0,
                                expense_ratio=0.50, portfolio_turnover=0.30)

    bench_returns = _synthetic_returns(999)
    leveraged_bench = _series(_navs_from_returns([r / 2 for r in bench_returns]))

    comparison = metrics.compare(fund, leveraged_bench)
    scored = score_one(fundamentals, risk, Thresholds(), DEFAULT_WEIGHTS,
                       benchmark=comparison)
    baseline = score_one(fundamentals, risk, Thresholds(), DEFAULT_WEIGHTS)

    assert scored.total == pytest.approx(baseline.total)


def test_report_shows_beta_and_jensen_alpha_alongside_naive_alpha():
    from mfscreener.report import render

    bench_returns = _synthetic_returns(1200)
    fund_returns = [2 * r for r in bench_returns]
    fund = _series(_navs_from_returns(fund_returns))
    bench = _series(_navs_from_returns(bench_returns))

    comparison = metrics.compare(fund, bench, label="Nifty Smallcap 250",
                                 scheme_name="Some Index Fund", scheme_code="999999")
    scored = score_one(
        Fundamentals(code="X", name="Leveraged Clone", aum_raw=30_000.0,
                     expense_ratio=0.50, portfolio_turnover=0.30),
        metrics.compute(fund),
        Thresholds(),
        DEFAULT_WEIGHTS,
        benchmark=comparison,
    )

    out = render([scored], [], category="Small Cap Fund", weights=DEFAULT_WEIGHTS,
                 thresholds=Thresholds(), top_n=5)

    assert "Jensen" in out
    assert "Beta" in out or "beta" in out
    assert "Sharpe" in out


# ------------------------------------------------------ structured web reports


def test_json_report_is_browser_safe_and_preserves_metric_priority(tmp_path):
    import json

    from mfscreener.json_report import build_report, update_manifest, write_report

    fund = _series([100 * (1.0004 ** i) for i in range(1200)])
    bench = _series([100 * (1.0003 ** i) for i in range(1200)])
    comparison = metrics.compare(
        fund, bench, label="Test Index", scheme_name="Test Index Fund", scheme_code="42"
    )
    scored = score_one(
        Fundamentals(code="X", name="Web Fund", aum_raw=30_000.0,
                     expense_ratio=0.50, portfolio_turnover=None),
        metrics.compute(fund), Thresholds(), DEFAULT_WEIGHTS, benchmark=comparison,
    )

    payload = build_report(
        [scored], [], category="Mid Cap Fund", weights=DEFAULT_WEIGHTS,
        thresholds=Thresholds(), top_n=5,
    )
    report_path = tmp_path / "mid-cap-fund-2026-08-29.json"
    write_report(report_path, payload)
    manifest_path = update_manifest(tmp_path)

    raw = report_path.read_text()
    parsed = json.loads(raw, parse_constant=lambda value: pytest.fail(value))
    manifest = json.loads(manifest_path.read_text())

    assert "NaN" not in raw
    assert parsed["funds"][0]["components"]["churn"] is None
    assert parsed["funds"][0]["benchmark"]["jensen_alpha_pct"] is not None
    assert parsed["funds"][0]["risk"]["sharpe"] is not None
    assert "Jensen's Alpha first" in parsed["methodology"]["ranking_note"]
    assert manifest["reports"] == [{
        "category": "Mid Cap Fund",
        "generated_on": dt.date.today().isoformat(),
        "file": report_path.name,
    }]
