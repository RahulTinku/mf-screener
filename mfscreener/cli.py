"""Command line entrypoint for the mutual fund screener."""
from __future__ import annotations

import argparse
import datetime as dt
import logging
import sys
from pathlib import Path
from typing import List, Optional, Sequence

from . import metrics
from .json_report import build_report as build_json_report
from .json_report import update_manifest, write_report as write_json_report
from .report import render
from .scoring import DEFAULT_WEIGHTS, Scored, Thresholds, rank, score_one, validate_weights
from .sources import (
    BENCHMARKS,
    BenchmarkSpec,
    FetchError,
    fetch_fundamentals,
    fetch_nav_history,
    find_benchmark_schemes,
    isin_to_mfapi_code,
    list_schemes,
)

LOG = logging.getLogger("mfscreener")

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CACHE = ROOT / "data"
DEFAULT_REPORTS = ROOT / "reports"

CATEGORIES = [
    "Small Cap Fund",
    "Mid Cap Fund",
    "Flexi Cap Fund",
    "Large Cap Fund",
    "Large & Mid Cap fund",
    "Multi Cap Fund",
    "Value Fund",
    "Focused Fund",
    "Contra Fund",
    "ELSS",
]


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="mfscreener",
        description=(
            "Screen Indian mutual funds on structural and behavioural factors "
            "rather than trailing returns. Generates hypotheses, not advice."
        ),
    )
    p.add_argument("--category", default="Small Cap Fund", choices=CATEGORIES)
    p.add_argument("--cache-dir", type=Path, default=DEFAULT_CACHE)
    p.add_argument("--out", type=Path, default=None)
    p.add_argument("--top", type=int, default=10, help="funds to detail in the report")
    p.add_argument("--workers", type=int, default=6)
    p.add_argument(
        "--min-aum", type=float, default=None, help="AUM floor in Rs crore"
    )
    p.add_argument(
        "--max-aum", type=float, default=None, help="AUM ceiling in Rs crore"
    )
    p.add_argument(
        "--max-expense", type=float, default=None, help="expense ratio ceiling in %%"
    )
    p.add_argument(
        "--min-years", type=float, default=None, help="minimum years of NAV history"
    )
    p.add_argument(
        "--common-window",
        action="store_true",
        help="measure every fund's risk stats over the same period, starting "
             "from the latest launch date among funds that clear --min-years. "
             "Removes the bias that penalises older funds for surviving "
             "crashes younger funds were never exposed to.",
    )
    p.add_argument(
        "--benchmark-code",
        default=None,
        help="AMFI scheme code of the index fund to benchmark against. "
             "Overrides the category default. Use when the auto-resolved proxy "
             "is wrong or you want a specific AMC's tracker.",
    )
    p.add_argument(
        "--no-benchmark",
        action="store_true",
        help="skip the active-vs-passive comparison entirely",
    )
    p.add_argument("--verbose", "-v", action="store_true")
    return p


def _resolve_benchmark(args, cache_dir: Path):
    """Return (label, scheme_name, scheme_code, nav_series) or None.

    When several index funds track the same index, the one with the deepest NAV
    history wins -- a longer overlap makes the alpha figure less dependent on
    its start date, which is the whole weakness this column exists to expose.
    """
    if args.no_benchmark:
        return None

    spec: Optional[BenchmarkSpec] = BENCHMARKS.get(args.category)

    if args.benchmark_code:
        series = fetch_nav_history(args.benchmark_code, cache_dir=cache_dir)
        if not series:
            LOG.warning("no NAV history for benchmark code %s", args.benchmark_code)
            return None
        label = spec.label if spec else "custom benchmark"
        return label, f"AMFI scheme {args.benchmark_code}", args.benchmark_code, series

    if spec is None:
        LOG.info("no default benchmark defined for %r", args.category)
        return None

    candidates = find_benchmark_schemes(spec, cache_dir=cache_dir)
    if not candidates:
        LOG.warning("no index fund matched benchmark spec %r", spec.label)
        return None
    LOG.info("%s benchmark candidates for %s", len(candidates), spec.label)

    best = None
    for candidate in candidates:
        series = fetch_nav_history(candidate.scheme_code, cache_dir=cache_dir)
        points = metrics.to_ascending(series)
        if not points:
            continue
        if best is None or points[0][0] < best[1]:
            best = (candidate, points[0][0], series)

    if best is None:
        LOG.warning("no benchmark candidate returned usable NAV history")
        return None

    candidate, first_date, series = best
    LOG.info(
        "benchmark: %s (AMFI %s), history from %s",
        candidate.scheme_name, candidate.scheme_code, first_date,
    )
    return spec.label, candidate.scheme_name, candidate.scheme_code, series


def _thresholds_from_args(args: argparse.Namespace) -> Thresholds:
    t = Thresholds()
    if args.min_aum is not None:
        t.min_aum_cr = args.min_aum
    if args.max_aum is not None:
        t.max_aum_cr = args.max_aum
    if args.max_expense is not None:
        t.max_expense_ratio = args.max_expense
    if args.min_years is not None:
        t.min_years_history = args.min_years
    return t


def run(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
    )

    weights = dict(DEFAULT_WEIGHTS)
    try:
        validate_weights(weights)
    except ValueError as exc:
        LOG.error("invalid weights: %s", exc)
        return 2

    thresholds = _thresholds_from_args(args)
    cache_dir: Path = args.cache_dir

    try:
        schemes = list_schemes(args.category, cache_dir=cache_dir)
        LOG.info("%s direct growth schemes in %s", len(schemes), args.category)

        fundamentals = fetch_fundamentals(
            schemes, cache_dir=cache_dir, workers=args.workers
        )
        LOG.info("fundamentals resolved for %s schemes", len(fundamentals))

        isin_map = isin_to_mfapi_code(cache_dir)
    except FetchError as exc:
        LOG.error("data fetch failed: %s", exc)
        LOG.error(
            "check that api.kuvera.in, api.mfapi.in and www.amfiindia.com are "
            "reachable from this network."
        )
        return 1

    # Fetch every NAV series up front so a common window can be derived from
    # the full set before any scoring happens.
    histories = {}
    for code, fund in fundamentals.items():
        mfapi_code = isin_map.get(fund.isin or "")
        if not mfapi_code:
            LOG.debug("no MFAPI mapping for %s (isin=%s)", code, fund.isin)
            continue
        series = fetch_nav_history(mfapi_code, cache_dir=cache_dir)
        if series:
            histories[code] = series

    since = None
    if args.common_window:
        since = metrics.common_start(
            list(histories.values()), min_years=thresholds.min_years_history
        )
        if since is None:
            LOG.warning("could not derive a common window; using full history")
        else:
            LOG.info("common window starts %s", since)

    try:
        benchmark = _resolve_benchmark(args, cache_dir)
    except FetchError as exc:
        LOG.warning("benchmark resolution failed, continuing without it: %s", exc)
        benchmark = None

    scored: List[Scored] = []
    for code, fund in fundamentals.items():
        series = histories.get(code)
        risk = metrics.compute(series, since=since) if series else metrics.RiskProfile()

        comparison = None
        if benchmark is not None and series:
            label, bench_name, bench_code, bench_series = benchmark
            comparison = metrics.compare(
                series,
                bench_series,
                since=since,
                label=label,
                scheme_name=bench_name,
                scheme_code=bench_code,
            )

        scored.append(score_one(fund, risk, thresholds, weights, benchmark=comparison))

    ranked = rank(scored)
    rejected = [s for s in scored if not s.qualified]

    if not ranked:
        LOG.error("no funds passed the structural filters")
        return 1

    report = render(
        ranked,
        rejected,
        category=args.category,
        weights=weights,
        thresholds=thresholds,
        top_n=args.top,
    )

    slug = args.category.lower().replace(" ", "-").replace("&", "and")
    out_path = args.out or DEFAULT_REPORTS / f"{slug}-{dt.date.today():%Y-%m-%d}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(report)

    json_path = out_path.with_suffix(".json")
    json_report = build_json_report(
        ranked,
        rejected,
        category=args.category,
        weights=weights,
        thresholds=thresholds,
        top_n=args.top,
    )
    write_json_report(json_path, json_report)
    manifest_path = update_manifest(out_path.parent)

    LOG.info("%s evaluated, %s qualified, %s excluded",
             len(scored), len(ranked), len(rejected))
    print(f"reports written to {out_path} and {json_path}")
    print(f"web manifest updated at {manifest_path}")
    for s in ranked[: args.top]:
        aum = s.fundamentals.aum_cr
        aum_str = f"{aum:>9,.0f}" if aum is not None else "      n/a"
        er = s.fundamentals.expense_ratio
        er_str = f"{er:.2f}" if er is not None else " n/a"
        bm = s.benchmark
        alpha_str = f"  a {bm.alpha_pct:+6.1f}pp" if bm and bm.usable else ""
        print(
            f"  {s.total:5.1f}  AUM {aum_str} Cr  ER {er_str}%{alpha_str}  "
            f"{s.display_name}"
        )

    return 0


def main() -> None:
    sys.exit(run())


if __name__ == "__main__":
    main()
