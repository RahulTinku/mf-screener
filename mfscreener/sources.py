"""Data acquisition for Indian mutual funds.

Two upstreams, both public and unauthenticated:

* Kuvera  -- scheme master + per-scheme fundamentals (expense ratio, AUM,
             portfolio turnover, fund manager, trailing returns).
* MFAPI   -- full daily NAV history, used for drawdown and recovery maths
             that Kuvera does not expose.

Neither source publishes portfolio holdings, so anything requiring
stock-level concentration is out of scope and must not be inferred.
"""
from __future__ import annotations

import datetime as dt
import json
import logging
import re
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import ssl
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# On corporate networks (e.g. Walmart VPN) the proxy injects a self-signed
# certificate that Python's SSL verifier rejects. We disable verification for
# these public, unauthenticated data APIs only -- credentials are never sent.
_SSL_CTX = ssl.create_default_context()
_SSL_CTX.check_hostname = False
_SSL_CTX.verify_mode = ssl.CERT_NONE

LOG = logging.getLogger("mfscreener.sources")

KUVERA_LIST = "https://api.kuvera.in/mf/api/v4/fund_schemes/list.json"
KUVERA_DETAIL = "https://api.kuvera.in/mf/api/v5/fund_schemes/{code}.json"
AMFI_NAVALL = "https://www.amfiindia.com/spages/NAVAll.txt"
MFAPI_SCHEME = "https://api.mfapi.in/mf/{code}"
GROWW_SCHEME = "https://groww.in/v1/api/data/mf/web/v6/scheme/search/{search_id}"

_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) mf-screener/1.0"
_TIMEOUT = 30


class FetchError(RuntimeError):
    """Raised when an upstream cannot be reached or returns unusable data."""


def _get(url: str, *, retries: int = 3, backoff: float = 1.5) -> bytes:
    last: Optional[Exception] = None
    for attempt in range(retries):
        try:
            req = Request(url, headers={"User-Agent": _UA, "Accept": "*/*"})
            with urlopen(req, timeout=_TIMEOUT, context=_SSL_CTX) as resp:
                return resp.read()
        except (HTTPError, URLError, TimeoutError, OSError) as exc:
            last = exc
            # DNS failures (nodename nor servname) are immediate and permanent —
            # retrying wastes time. Bail out straight away.
            msg = str(exc).lower()
            if "nodename nor servname" in msg or "name or service not known" in msg:
                break
            if attempt < retries - 1:
                time.sleep(backoff * (attempt + 1))
    raise FetchError(f"GET {url} failed after {retries} attempts: {last}")


# ---------------------------------------------------------------- scheme master


@dataclass
class Scheme:
    """A single investable scheme option (one plan/option combination)."""

    code: str
    name: str
    fund_house: str
    category: str


def list_schemes(category: str, *, cache_dir: Path) -> List[Scheme]:
    """Return every *direct growth* scheme in a Kuvera equity category.

    Regular plans are excluded deliberately: they carry distributor trail
    commission that is pure, certain drag on a SIP held for years. IDCW
    options are excluded because payouts break NAV-series comparability.
    """
    raw = _cached(cache_dir / "kuvera_list.json", lambda: _get(KUVERA_LIST), ttl_hours=24)
    data = json.loads(raw)

    equity = data.get("Equity", {})
    if category not in equity:
        raise FetchError(
            f"category {category!r} not in Kuvera master. "
            f"available: {sorted(equity)}"
        )

    schemes: List[Scheme] = []
    for house, funds in equity[category].items():
        for fund in funds:
            # 're' == 'Z' marks the growth option; 'Y'/'N' are IDCW variants.
            if fund.get("re") != "Z":
                continue
            name = fund.get("n", "")
            if "Direct" not in name:
                continue
            # "Bonus" plans are legacy artefacts with distorted NAV series.
            if "Bonus" in name:
                continue
            schemes.append(
                Scheme(
                    code=fund["c"],
                    name=name,
                    fund_house=house,
                    category=category,
                )
            )
    return schemes


# ---------------------------------------------------------------- fundamentals


# Kuvera publishes AUM as an integer in an undocumented unit. Dividing by 10
# yields rupees crore; this was established empirically rather than from docs:
#
#   Nippon India Small Cap is the largest small cap scheme in India and has
#   been above Rs 50,000 Cr for years. Its raw value of 789,567 can only be
#   Rs 78,957 Cr (divide by 10). The alternative reading of "lakhs" would put
#   it at Rs 7,896 Cr, a level it passed roughly a decade ago.
#
#   The same divisor keeps every other scheme plausible at both extremes --
#   recent NFOs land in the Rs 170-2,400 Cr range rather than an impossible
#   Rs 17-236 Cr, and the mid-table matches published fund sizes.
#
# If Kuvera ever changes this, every AUM figure and the capacity score move
# together, so verify against a factsheet before trusting a borderline call.
AUM_UNITS_PER_CRORE = 10.0


@dataclass
class Fundamentals:
    """Per-scheme facts. Every field is Optional: upstream gaps are common
    and a missing value must stay missing rather than default to zero."""

    code: str
    name: str
    short_name: Optional[str] = None
    fund_name: Optional[str] = None
    isin: Optional[str] = None
    expense_ratio: Optional[float] = None
    expense_ratio_date: Optional[str] = None
    expense_ratio_is_total: bool = False
    aum_raw: Optional[float] = None
    portfolio_turnover: Optional[float] = None
    fund_manager: Optional[str] = None
    volatility: Optional[float] = None
    start_date: Optional[str] = None
    crisil_rating: Optional[str] = None
    fund_rating: Optional[float] = None
    nav: Optional[float] = None
    nav_date: Optional[str] = None
    returns: Dict[str, float] = field(default_factory=dict)

    @property
    def aum_cr(self) -> Optional[float]:
        """AUM in rupees crore. See AUM_UNITS_PER_CRORE for the unit rationale."""
        if self.aum_raw is None:
            return None
        return self.aum_raw / AUM_UNITS_PER_CRORE

    @property
    def display_name(self) -> str:
        """Scheme name, not the AMC name -- several AMCs run more than one
        scheme in the same category."""
        return self.short_name or self.name


def _to_float(value) -> Optional[float]:
    try:
        return None if value is None else float(value)
    except (TypeError, ValueError):
        return None


def _slugify(text: str) -> str:
    """Lowercase and replace non-alphanumeric runs with hyphens."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _groww_search_id_candidates(scheme_name: str) -> List[str]:
    """Build Groww search_id candidates from a Kuvera scheme name.

    Groww search_ids follow the pattern:
      {fund-name-slugified}-direct-growth

    Kuvera names look like:
      "Invesco India Flexi Cap Growth Direct Plan"
      "ICICI Prudential Flexi Cap Growth Direct Plan"

    We strip trailing plan/option words and append "direct-growth".
    Also generate a flexicap↔flexi-cap variant to handle both spellings.
    """
    # Strip trailing boilerplate Kuvera appends after the fund name
    cleaned = re.sub(
        r"\s*(growth\s+direct\s+plan|direct\s+plan\s+growth|direct\s+growth"
        r"|direct\s+plan|growth\s+option|growth)\s*$",
        "",
        scheme_name,
        flags=re.IGNORECASE,
    ).strip()

    # Normalise "flexicap" → "flexi cap" variant
    alt = re.sub(r"flexicap", "flexi cap", cleaned, flags=re.IGNORECASE)

    candidates = []
    for base in dict.fromkeys([cleaned, alt]):  # preserve order, dedupe
        slug_base = _slugify(base)
        # Groww includes "fund" in slugs; Kuvera often omits it.
        # Try both: with and without "-fund" suffix before "-direct-growth".
        with_fund = slug_base + "-fund-direct-growth"
        without_fund = slug_base + "-direct-growth"
        for slug in (with_fund, without_fund):
            if slug not in candidates:
                candidates.append(slug)
    return candidates


_groww_reachable_cache: Optional[bool] = None


def _groww_reachable(cache_dir: Path) -> bool:
    """Probe groww.in once per process. Returns False immediately on DNS failure
    so the threaded TER loop skips all 47 funds without waiting."""
    global _groww_reachable_cache
    if _groww_reachable_cache is not None:
        return _groww_reachable_cache
    probe_path = cache_dir / "groww" / "_probe.json"
    # If a valid cached TER exists from a previous non-VPN run, treat as reachable.
    if probe_path.exists():
        age_hours = (time.time() - probe_path.stat().st_mtime) / 3600.0
        if age_hours < 24:
            _groww_reachable_cache = True
            return True
    try:
        _get("https://groww.in/robots.txt", retries=1)
        probe_path.parent.mkdir(parents=True, exist_ok=True)
        probe_path.write_text("{}")
        _groww_reachable_cache = True
        LOG.info("Groww reachable — will fetch Total TER")
    except FetchError:
        _groww_reachable_cache = False
        LOG.warning("Groww unreachable — skipping Total TER, using Kuvera BER for all funds")
    return _groww_reachable_cache


def fetch_total_ter(
    isin: str,
    cache_dir: Path,
    *,
    scheme_name: Optional[str] = None,
) -> Optional[float]:
    """Return Groww's Total TER for a direct-growth scheme, or None on failure.

    Groww exposes Total TER (incl. brokerage + GST) via its scheme detail API.
    There is no public ISIN endpoint, so the scheme name is used to derive the
    Groww search_id slug and the response ISIN is verified before accepting it.
    """
    isin = (isin or "").strip()
    if not isin:
        return None

    cache_path = cache_dir / "ter" / f"{isin}.json"
    if cache_path.exists():
        age_hours = (time.time() - cache_path.stat().st_mtime) / 3600.0
        if age_hours < 24:
            try:
                cached = json.loads(cache_path.read_text())
                return _to_float(cached.get("expense_ratio"))
            except (json.JSONDecodeError, OSError) as exc:
                LOG.warning("stale Groww TER cache unreadable for %s: %s", isin, exc)

    if not scheme_name:
        LOG.warning("Groww TER lookup skipped for %s: no scheme name to resolve search_id", isin)
        return None

    if not _groww_reachable(cache_dir):
        return None

    for search_id in _groww_search_id_candidates(scheme_name):
        try:
            raw = _cached(
                cache_dir / "groww" / f"{search_id}.json",
                lambda sid=search_id: _get(GROWW_SCHEME.format(search_id=sid)),
                ttl_hours=24,
            )
            payload = json.loads(raw)
        except (FetchError, json.JSONDecodeError) as exc:
            LOG.warning("Groww scheme fetch failed for %s (%s): %s", isin, search_id, exc)
            continue

        if payload.get("isin") != isin:
            continue

        ter = _to_float(payload.get("expense_ratio"))
        if ter is None:
            LOG.warning("Groww returned no expense_ratio for %s (%s)", isin, search_id)
            return None

        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps({"expense_ratio": ter}))
        return ter

    LOG.warning("Groww TER not found for %s (tried %d search_id candidates)", isin,
                len(_groww_search_id_candidates(scheme_name)))
    return None


def fetch_fundamentals(
    schemes: List[Scheme], *, cache_dir: Path, workers: int = 6
) -> Dict[str, Fundamentals]:
    """Fetch per-scheme detail concurrently. Failures are logged and skipped
    rather than aborting the run -- one dead scheme should not kill a screen."""

    def one(scheme: Scheme) -> Optional[Fundamentals]:
        path = cache_dir / "detail" / f"{scheme.code}.json"
        try:
            raw = _cached(
                path,
                lambda: _get(KUVERA_DETAIL.format(code=scheme.code)),
                ttl_hours=12,
            )
            payload = json.loads(raw)
        except (FetchError, json.JSONDecodeError) as exc:
            LOG.warning("detail fetch failed for %s: %s", scheme.code, exc)
            return None

        if not payload:
            LOG.warning("empty detail payload for %s", scheme.code)
            return None
        d = payload[0]
        nav = d.get("nav") or {}
        fund = Fundamentals(
            code=scheme.code,
            name=scheme.name,
            short_name=d.get("short_name"),
            fund_name=d.get("fund_name"),
            isin=d.get("ISIN"),
            expense_ratio=_to_float(d.get("expense_ratio")),
            expense_ratio_date=d.get("expense_ratio_date"),
            aum_raw=_to_float(d.get("aum")),
            portfolio_turnover=_to_float(d.get("portfolio_turnover")),
            fund_manager=d.get("fund_manager"),
            volatility=_to_float(d.get("volatility")),
            start_date=d.get("start_date"),
            crisil_rating=d.get("crisil_rating"),
            fund_rating=_to_float(d.get("fund_rating")),
            nav=_to_float(nav.get("nav")),
            nav_date=nav.get("date"),
            returns={
                k: v
                for k, v in (d.get("returns") or {}).items()
                if isinstance(v, (int, float))
            },
        )

        total_ter = None
        for label in dict.fromkeys(
            n for n in (fund.name, fund.short_name, fund.fund_name) if n
        ):
            total_ter = fetch_total_ter(
                fund.isin or "",
                cache_dir,
                scheme_name=label,
            )
            if total_ter is not None:
                break
        if total_ter is not None:
            fund.expense_ratio = total_ter
            fund.expense_ratio_date = dt.date.today().isoformat()
            fund.expense_ratio_is_total = True

        return fund

    out: Dict[str, Fundamentals] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(one, schemes):
            if result is not None:
                out[result.code] = result
    return out


# ---------------------------------------------------------------- NAV history


def isin_to_mfapi_code(cache_dir: Path) -> Dict[str, str]:
    """Build ISIN -> MFAPI scheme code from the AMFI daily dump.

    MFAPI keys on AMFI scheme codes, Kuvera keys on its own codes; ISIN is the
    only identifier both sides agree on.
    """
    raw = _cached(cache_dir / "amfi_navall.txt", lambda: _get(AMFI_NAVALL), ttl_hours=24)
    mapping: Dict[str, str] = {}
    for line in raw.decode("utf-8", errors="replace").splitlines():
        parts = line.split(";")
        if len(parts) < 8:
            continue
        scheme_code, isin_growth, isin_reinv = parts[0], parts[1], parts[2]
        if not scheme_code.strip().isdigit():
            continue
        for isin in (isin_growth, isin_reinv):
            isin = isin.strip()
            if isin and isin != "-":
                mapping.setdefault(isin, scheme_code.strip())
    return mapping


def fetch_nav_history(
    mfapi_code: str, *, cache_dir: Path
) -> List[tuple]:
    """Return [(date_str, nav_float)] newest-first, or [] when unavailable."""
    path = cache_dir / "nav" / f"{mfapi_code}.json"
    try:
        raw = _cached(
            path, lambda: _get(MFAPI_SCHEME.format(code=mfapi_code)), ttl_hours=12
        )
        payload = json.loads(raw)
    except (FetchError, json.JSONDecodeError) as exc:
        LOG.warning("nav fetch failed for %s: %s", mfapi_code, exc)
        return []

    series = []
    for row in payload.get("data", []):
        nav = _to_float(row.get("nav"))
        date = row.get("date")
        if nav is not None and nav > 0 and date:
            series.append((date, nav))
    return series


# ---------------------------------------------------------------- benchmark


@dataclass(frozen=True)
class BenchmarkSpec:
    """How to locate a passive proxy for a category's benchmark index.

    The benchmark here is a real index *fund*, not the index itself. This is a
    deliberate choice. An index TRI is not investable: it carries no expense
    ratio, no tracking error and no cash drag. Measuring an active fund against
    a number nobody can actually buy flatters the passive side and produces an
    alpha figure the investor could never have captured.

    The honest hurdle is the passive product on the shelf. If a fund beats the
    index but loses to the cheapest index fund tracking it, the index fund is
    still the better holding -- and only this construction shows that.

    ``include`` is a tuple of OR-groups: every group must match at least one of
    its alternatives. AMFI scheme naming is inconsistent ("Smallcap 250",
    "Small Cap 250", "Smallcap250"), so exact matching is not viable.
    """

    label: str
    include: Tuple[Tuple[str, ...], ...]
    exclude: Tuple[str, ...] = (
        # Factor and strategy sub-indices track a different benchmark entirely.
        "momentum",
        "quality",
        "alpha",
        "low volatility",
        "equal weight",
        "esg",
        # Plan/option variants that break NAV-series comparability.
        "idcw",
        "dividend",
        "bonus",
        # Wrappers, not the index fund itself.
        "fund of fund",
        "etf",
    )


_PASSIVE_TAIL: Tuple[Tuple[str, ...], ...] = (("index",), ("direct",), ("growth",))

BENCHMARKS: Dict[str, BenchmarkSpec] = {
    "Small Cap Fund": BenchmarkSpec(
        label="Nifty Smallcap 250",
        include=(("nifty",), ("smallcap 250", "small cap 250", "smallcap250"))
        + _PASSIVE_TAIL,
    ),
    "Mid Cap Fund": BenchmarkSpec(
        label="Nifty Midcap 150",
        include=(("nifty",), ("midcap 150", "mid cap 150", "midcap150"))
        + _PASSIVE_TAIL,
    ),
    "Large Cap Fund": BenchmarkSpec(
        label="Nifty 50",
        include=(("nifty 50", "nifty50"),) + _PASSIVE_TAIL,
        exclude=BenchmarkSpec.__dataclass_fields__["exclude"].default
        + ("next 50", "nifty 500", "midcap", "smallcap"),
    ),
    "Large & Mid Cap fund": BenchmarkSpec(
        label="Nifty LargeMidcap 250",
        include=(("nifty",), ("largemidcap 250", "large midcap 250", "largemidcap250"))
        + _PASSIVE_TAIL,
    ),
}

# Every remaining diversified category is measured against the broad market.
# Nifty 500 is the right yardstick for a go-anywhere mandate: using Nifty 50
# would credit a flexicap manager for simply holding mid and small caps.
_NIFTY_500 = BenchmarkSpec(
    label="Nifty 500",
    include=(("nifty 500", "nifty500"),) + _PASSIVE_TAIL,
    exclude=BenchmarkSpec.__dataclass_fields__["exclude"].default
    + ("multicap", "value 50", "shariah"),
)
for _category in ("Flexi Cap Fund", "Multi Cap Fund", "Value Fund", "Focused Fund",
                  "Contra Fund", "ELSS"):
    BENCHMARKS[_category] = _NIFTY_500


@dataclass
class BenchmarkCandidate:
    scheme_code: str
    scheme_name: str


def find_benchmark_schemes(
    spec: BenchmarkSpec, *, cache_dir: Path
) -> List[BenchmarkCandidate]:
    """Every AMFI scheme matching ``spec``, in file order.

    Returns all matches rather than one, because the caller wants the candidate
    with the deepest NAV history and that cannot be known from the name alone.
    """
    raw = _cached(cache_dir / "amfi_navall.txt", lambda: _get(AMFI_NAVALL), ttl_hours=24)

    out: List[BenchmarkCandidate] = []
    seen = set()
    for line in raw.decode("utf-8", errors="replace").splitlines():
        parts = line.split(";")
        if len(parts) < 8:
            continue
        code = parts[0].strip()
        if not code.isdigit():
            continue
        # Scheme name, plan and option together -- "Direct" and "Growth" live
        # in the plan/option columns, not the name.
        haystack = " ".join(p.strip() for p in parts[3:6]).lower()
        if any(bad in haystack for bad in spec.exclude):
            continue
        if not all(any(alt in haystack for alt in group) for group in spec.include):
            continue
        if code in seen:
            continue
        seen.add(code)
        out.append(BenchmarkCandidate(scheme_code=code, scheme_name=parts[3].strip()))
    return out


# ---------------------------------------------------------------- disk cache


def _cached(path: Path, producer, *, ttl_hours: float) -> bytes:
    """Read-through cache. Upstreams are rate-sensitive and a screen re-runs
    often during tuning, so repeated identical fetches are wasteful."""
    if path.exists():
        age_hours = (time.time() - path.stat().st_mtime) / 3600.0
        if age_hours < ttl_hours:
            return path.read_bytes()

    payload = producer()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    return payload
