"""Structured report output for the static web viewer."""
from __future__ import annotations

import datetime as dt
import json
import math
from dataclasses import asdict
from pathlib import Path
from typing import Dict, List, Optional

from .report import MIN_TRUSTWORTHY_BENCHMARK_YEARS, _benchmark_of
from .scoring import Scored, Thresholds

SCHEMA_VERSION = 1


def _clean(value):
    """Return JSON-safe values; JSON's NaN extension is not valid on the web."""
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, dt.date):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: _clean(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_clean(item) for item in value]
    return value


def _fund(s: Scored, rank: Optional[int] = None) -> dict:
    fundamentals = s.fundamentals
    risk = asdict(s.risk)
    benchmark = asdict(s.benchmark) if s.benchmark is not None else None
    return _clean({
        "rank": rank,
        "code": s.code,
        "name": s.display_name,
        "score": round(s.total, 2),
        "qualified": s.qualified,
        "fundamentals": {
            "aum_cr": fundamentals.aum_cr,
            "expense_ratio": fundamentals.expense_ratio,
            "expense_ratio_date": fundamentals.expense_ratio_date,
            "expense_ratio_is_total": fundamentals.expense_ratio_is_total,
            "portfolio_turnover": fundamentals.portfolio_turnover,
            "fund_manager": fundamentals.fund_manager,
            "start_date": fundamentals.start_date,
        },
        "risk": risk,
        "components": s.components,
        "benchmark": benchmark,
        "flags": s.flags,
        "rejected_because": s.rejected_because,
    })


def build_report(
    ranked: List[Scored],
    rejected: List[Scored],
    *,
    category: str,
    weights: Dict[str, float],
    thresholds: Thresholds,
    top_n: int,
) -> dict:
    """Build the stable data contract consumed by the static viewer."""
    benchmark = _benchmark_of(ranked)
    shown = ranked[:top_n]
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_on": dt.date.today().isoformat(),
        "category": category,
        "summary": {
            "evaluated": len(ranked) + len(rejected),
            "qualified": len(ranked),
            "shown": len(shown),
            "benchmark": _clean(asdict(benchmark)) if benchmark else None,
            "short_benchmark_window": bool(
                benchmark and benchmark.years is not None
                and benchmark.years < MIN_TRUSTWORTHY_BENCHMARK_YEARS
            ),
        },
        "methodology": {
            "weights": weights,
            "thresholds": asdict(thresholds),
            "ranking_note": (
                "The structural score does not include alpha. For fund selection, "
                "read Jensen's Alpha first, Sharpe second, then rolling benchmark beat rate."
            ),
        },
        "funds": [_fund(s, rank=index) for index, s in enumerate(shown, start=1)],
        "excluded": [_fund(s) for s in rejected],
    }


def write_report(path: Path, report: dict) -> None:
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")


def update_manifest(reports_dir: Path) -> Path:
    """Index all structured reports so the browser can discover them."""
    entries = []
    for path in reports_dir.glob("*.json"):
        if path.name == "index.json":
            continue
        try:
            payload = json.loads(path.read_text())
        except (json.JSONDecodeError, OSError):
            continue
        if payload.get("schema_version") != SCHEMA_VERSION:
            continue
        entries.append({
            "category": payload.get("category"),
            "generated_on": payload.get("generated_on"),
            "file": path.name,
        })

    entries.sort(key=lambda item: (item["category"] or "", item["generated_on"] or ""),
                 reverse=True)
    manifest = {"schema_version": SCHEMA_VERSION, "reports": entries}
    manifest_path = reports_dir / "index.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest_path
