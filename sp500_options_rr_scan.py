#!/usr/bin/env python3
"""S&P 500 stock-options R:R scanner.

Ranks long call/put candidates by *probability-adjusted* risk/reward:
  - realized vol (RV20) vs ATM implied vol  -> is the option cheap or rich?
  - trend quality from TradingView bulk scan -> is direction supported?
  - empirical 5y forward-return distribution -> honest P(profit), EV multiple

Data:
  TradingView scanner (bulk technicals, one POST for the whole universe)
  CBOE delayed quotes (full chain, no auth; iv field is a DECIMAL)
  Yahoo chart v8 (5y daily history for empirical distributions)
"""
from __future__ import annotations

import json
import math
import random
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from statistics import NormalDist

N = NormalDist()
RISK_FREE = 0.042
SCRIPTS_DIR = Path("/root/.hermes/profiles/trader/scripts")
CACHE_DIR = Path("/root/.hermes/profiles/trader/cache/scratch/sp500_opt_cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

MIN_OPEN_INTEREST = 100
MAX_SPREAD_PCT = 0.18          # bid/ask spread as share of mid
MAX_PREMIUM_DOLLARS = 2000     # one contract; budget tiers do the real filtering
MIN_DOLLAR_VOLUME = 20_000_000
TARGET_DTE = 45
SECONDARY_DTE = 90
SIM_PATHS = 20_000


@dataclass
class Contract:
    ticker: str
    kind: str            # "call" | "put"
    expiry: date
    dte: int
    strike: float
    bid: float
    ask: float
    iv: float            # decimal, e.g. 0.28
    open_interest: int
    volume: int

    @property
    def mid(self) -> float:
        return (self.bid + self.ask) / 2

    @property
    def cost(self) -> float:
        return self.ask * 100

    @property
    def spread_pct(self) -> float:
        return (self.ask - self.bid) / self.mid if self.mid > 0 else 1.0


@dataclass
class Candidate:
    ticker: str
    kind: str
    spot: float
    expiry: date
    dte: int
    strike: float
    atm_iv: float
    rv20: float
    rv60: float
    rv_clean: float
    cost: float
    breakeven: float
    p_profit_bs: float
    p_profit_emp: float
    ev_payoff: float
    ev_multiple: float
    p75_multiple: float
    p90_multiple: float
    open_interest: int
    spread_pct: float
    trend_score: float
    total_score: float


# ---------------------------------------------------------------- fetch layer

def fetch_json(url: str, payload: dict | None = None, timeout: int = 30) -> dict:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36",
        "Accept": "application/json",
    }
    data = None
    method = "GET"
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
        method = "POST"
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode())


def load_universe(path: Path) -> list[str]:
    tickers = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            tickers.append(line)
    return tickers


def fetch_technicals(tickers: list[str]) -> dict[str, dict]:
    """One market-wide TradingView scan, filtered locally to the universe.

    The name-match filter silently truncates long lists (only ~47/488 came back),
    so pull all liquid US stocks by market cap and intersect instead.
    """
    columns = [
        "name", "close", "RSI", "ATR", "SMA20", "SMA50", "SMA200",
        "volume", "average_volume_30d_calc", "market_cap_basic",
        "High.3M.all", "price_52_week_high", "price_52_week_low",
        "MACD.macd", "MACD.signal", "ChaikinMoneyFlow", "MoneyFlow",
    ]
    body = {
        "filter": [
            {"left": "market_cap_basic", "operation": "greater", "right": 1e9},
            {"left": "type", "operation": "equal", "right": "stock"},
        ],
        "options": {"lang": "en"},
        "markets": ["america"],
        "symbols": {"query": {"types": []}, "tickers": []},
        "columns": columns,
        "sort": {"sortBy": "market_cap_basic", "sortOrder": "desc"},
        "range": [0, 2000],
    }
    payload = fetch_json("https://scanner.tradingview.com/america/scan", body)
    by_name = {row["d"][0]: dict(zip(columns, row["d"])) for row in payload.get("data", [])}

    rows: dict[str, dict] = {}
    for ticker in tickers:
        for alias in (ticker, ticker.replace("-", "."), ticker.replace(".", "-")):
            if alias in by_name:
                rows[ticker] = by_name[alias]
                break
    return rows


def fetch_cboe_chain(ticker: str) -> dict | None:
    cache_file = CACHE_DIR / f"chain_{ticker}.json"
    if cache_file.exists() and time.time() - cache_file.stat().st_mtime < 6 * 3600:
        return json.loads(cache_file.read_text())
    symbol = ticker.replace(".", "/")
    try:
        payload = fetch_json(f"https://cdn.cboe.com/api/global/delayed_quotes/options/{symbol}.json")
    except (urllib.error.URLError, TimeoutError, ValueError):
        return None
    if "data" not in payload:
        return None
    cache_file.write_text(json.dumps(payload))
    return payload


def fetch_history(ticker: str) -> list[float]:
    """5y of daily closes; [] when unavailable."""
    cache_file = CACHE_DIR / f"hist_{ticker}.json"
    if cache_file.exists() and time.time() - cache_file.stat().st_mtime < 12 * 3600:
        return json.loads(cache_file.read_text())
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           "?range=5y&interval=1d&includePrePost=false")
    try:
        payload = fetch_json(url)
        result = payload["chart"]["result"][0]
        closes = result["indicators"]["quote"][0]["close"]
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, TypeError, ValueError):
        return []
    cleaned = [float(price) for price in closes if price is not None]
    cache_file.write_text(json.dumps(cleaned))
    return cleaned


# ------------------------------------------------------------- parse helpers

def parse_osocc(symbol: str) -> tuple[date, str, float] | None:
    """OCC: TICKER + YYMMDD + C/P + strike*1000 (8 digits)."""
    body = symbol.strip().replace(" ", "")
    digits = body[-15:]
    try:
        year = 2000 + int(digits[0:2])
        month = int(digits[2:4])
        day = int(digits[4:6])
        kind = "call" if digits[6] == "C" else "put"
        strike = int(digits[7:15]) / 1000.0
        return date(year, month, day), kind, strike
    except ValueError:
        return None


def parse_chain(ticker: str, payload: dict) -> tuple[float, list[Contract]]:
    data = payload["data"]
    spot = float(data.get("current_price") or 0)
    today = date.today()
    contracts = []
    for raw in data.get("options", []):
        parsed = parse_osocc(raw["option"])
        if parsed is None:
            continue
        expiry, kind, strike = parsed
        dte = (expiry - today).days
        implied_vol = float(raw.get("iv") or 0)
        if dte <= 0 or implied_vol <= 0:
            continue
        contracts.append(Contract(
            ticker=ticker, kind=kind, expiry=expiry, dte=dte, strike=strike,
            bid=float(raw.get("bid") or 0), ask=float(raw.get("ask") or 0),
            iv=implied_vol, open_interest=int(raw.get("open_interest") or 0),
            volume=int(raw.get("volume") or 0),
        ))
    return spot, contracts


def nearest_expiries(contracts: list[Contract], target_dte: int, tolerance: int = 18) -> list[date]:
    expiries = sorted({contract.expiry for contract in contracts
                       if abs(contract.dte - target_dte) <= tolerance})
    if not expiries:
        return []
    best = min(expiries, key=lambda expiry: abs((expiry - date.today()).days - target_dte))
    return [best]


# ------------------------------------------------------------- option math

def bs_prob_above(spot: float, level: float, iv: float, dte: int, div_yield: float = 0.0) -> float:
    if iv <= 0 or dte <= 0:
        return 0.0
    t = dte / 365
    d2 = (math.log(spot / level) + (RISK_FREE - div_yield - 0.5 * iv * iv) * t) / (iv * math.sqrt(t))
    return N.cdf(d2)


def realized_vol(closes: list[float], window: int, drop_largest: int = 0) -> float:
    """Annualized close-to-close vol; optionally drop the N largest |returns|.

    Dropping the largest move strips the earnings-day gap, which otherwise inflates
    RV20 for ~4 weeks after every report and fakes a 'cheap vol' signal.
    """
    if len(closes) < window + 1:
        return 0.0
    recent = closes[-(window + 1):]
    returns = [math.log(recent[i] / recent[i - 1]) for i in range(1, len(recent))
               if recent[i - 1] > 0 and recent[i] > 0]
    if len(returns) < window - 5:
        return 0.0
    if drop_largest > 0 and len(returns) > drop_largest + 5:
        ranked = sorted(range(len(returns)), key=lambda index: abs(returns[index]), reverse=True)
        removed = set(ranked[:drop_largest])
        returns = [value for index, value in enumerate(returns) if index not in removed]
    mean = sum(returns) / len(returns)
    variance = sum((value - mean) ** 2 for value in returns) / (len(returns) - 1)
    return math.sqrt(variance) * math.sqrt(252)


def empirical_forward_moves(closes: list[float], horizon_days: int) -> list[float]:
    """Overlapping forward returns over the same horizon (fractional)."""
    horizon = max(1, horizon_days)
    if len(closes) <= horizon + 10:
        return []
    moves = []
    for index in range(0, len(closes) - horizon):
        start, end = closes[index], closes[index + horizon]
        if start > 0:
            moves.append(end / start - 1)
    return moves


def monte_carlo_multiple(spot: float, strike: float, iv: float, dte: int,
                         premium: float, kind: str, seed: int) -> tuple[float, float, float]:
    """Median, P75 and P95 payoff multiple from a fixed-seed lognormal."""
    rng = random.Random(seed)
    t = dte / 365
    drift = (RISK_FREE - 0.5 * iv * iv) * t
    shock = iv * math.sqrt(t)
    multiples = []
    for _ in range(SIM_PATHS):
        terminal = spot * math.exp(drift + shock * rng.gauss(0, 1))
        payoff = max(terminal - strike, 0) if kind == "call" else max(strike - terminal, 0)
        multiples.append(payoff / premium if premium > 0 else 0.0)
    multiples.sort()
    return (multiples[len(multiples) // 2],
            multiples[int(len(multiples) * 0.75)],
            multiples[int(len(multiples) * 0.95)])


def evaluate_contract(contract: Contract, spot: float, atm_iv: float,
                      rv20: float, rv60: float, rv_clean: float, closes: list[float],
                      trend_score: float) -> Candidate | None:
    if contract.ask <= 0 or contract.mid <= 0 or contract.cost > MAX_PREMIUM_DOLLARS:
        return None
    if contract.open_interest < MIN_OPEN_INTEREST or contract.spread_pct > MAX_SPREAD_PCT:
        return None

    breakeven = (contract.strike + contract.ask if contract.kind == "call"
                 else contract.strike - contract.ask)
    if breakeven <= 0:
        return None

    p_above = bs_prob_above(spot, breakeven, contract.iv, contract.dte)
    p_profit_bs = p_above if contract.kind == "call" else 1.0 - p_above

    horizon = max(1, round(contract.dte * 5 / 7))
    moves = empirical_forward_moves(closes, horizon)
    if not moves:
        return None
    payoffs = []
    for move in moves:
        terminal = spot * (1 + move)
        payoff = (max(terminal - contract.strike, 0) if contract.kind == "call"
                  else max(contract.strike - terminal, 0))
        payoffs.append(payoff - contract.ask)
    p_profit_emp = sum(1 for pnl in payoffs if pnl > 0) / len(payoffs)
    expected_payoff = sum(max(pnl + contract.ask, 0) for pnl in payoffs) / len(payoffs)
    ev_multiple = expected_payoff / contract.ask

    ordered = sorted((max(pnl + contract.ask, 0)) / contract.ask for pnl in payoffs)
    p75_multiple = ordered[int(len(ordered) * 0.75)]
    p90_multiple = ordered[int(len(ordered) * 0.90)]

    vol_reference = rv_clean if rv60 <= 0 else min(rv_clean, rv60 * 1.4)
    vol_edge = max(-0.20, min(0.20, vol_reference - atm_iv))
    if contract.kind == "put":
        vol_edge *= 0.7   # puts carry skew; haircut the apparent cheapness

    total_score = (
        ev_multiple * 6.0
        + p_profit_emp * 12.0
        + vol_edge * 40.0
        + trend_score
        + min(contract.open_interest, 5000) / 1000
        - contract.spread_pct * 8.0
    )

    return Candidate(
        ticker=contract.ticker, kind=contract.kind, spot=spot, expiry=contract.expiry,
        dte=contract.dte, strike=contract.strike, atm_iv=atm_iv, rv20=rv20, rv60=rv60,
        rv_clean=rv_clean,
        cost=contract.cost, breakeven=breakeven, p_profit_bs=p_profit_bs,
        p_profit_emp=p_profit_emp, ev_payoff=expected_payoff, ev_multiple=ev_multiple,
        p75_multiple=p75_multiple, p90_multiple=p90_multiple,
        open_interest=contract.open_interest, spread_pct=contract.spread_pct,
        trend_score=trend_score, total_score=total_score,
    )


def trend_score(values: dict) -> tuple[float, float]:
    """0-10 directional quality; positive = bullish, negative = bearish."""
    close = float(values["close"])
    sma20, sma50, sma200 = values.get("SMA20"), values.get("SMA50"), values.get("SMA200")
    rsi = float(values.get("RSI") or 50)
    macd, signal = values.get("MACD.macd"), values.get("MACD.signal")
    high_3m = values.get("High.3M.all") or close
    score = 0.0
    if sma20 and sma50 and sma200:
        if close > sma20 > sma50 > sma200:
            score += 4.0
        elif close > sma50 > sma200:
            score += 2.5
        elif close < sma20 < sma50 < sma200:
            score -= 4.0
        elif close < sma50 < sma200:
            score -= 2.5
    if macd is not None and signal is not None:
        score += 1.5 if macd > signal else -1.5
    if rsi > 70:
        score -= 1.0
    elif rsi > 55:
        score += 1.0
    elif rsi < 30:
        score -= 1.0
    elif rsi < 45:
        score -= 0.5
    drawdown = (close / high_3m - 1) if high_3m else 0.0
    if -0.15 < drawdown < -0.03:
        score += 1.5
    return max(-8.0, min(8.0, score)), drawdown


def choose_strikes(contracts: list[Contract], spot: float, kind: str,
                   expiry: date, atr: float) -> list[Contract]:
    """Near-the-money band only; affordability is applied later per budget tier."""
    same = [contract for contract in contracts
            if contract.kind == kind and contract.expiry == expiry and contract.ask > 0]
    if not same:
        return []
    if kind == "call":
        pool = [contract for contract in same
                if spot * 0.98 <= contract.strike <= spot + 3.0 * atr]
    else:
        pool = [contract for contract in same
                if spot - 3.0 * atr <= contract.strike <= spot * 1.02]
    pool.sort(key=lambda contract: abs(contract.strike - spot))
    return pool[:25]


def atm_iv_for(contracts: list[Contract], expiry: date, spot: float) -> float:
    same = [contract for contract in contracts
            if contract.expiry == expiry and contract.iv > 0 and abs(contract.strike - spot) / spot < 0.03]
    if not same:
        return 0.0
    values = sorted(contract.iv for contract in same)
    return values[len(values) // 2]


# ------------------------------------------------------------------- pipeline

def analyze_ticker(ticker: str, values: dict) -> list[Candidate]:
    payload = fetch_cboe_chain(ticker)
    if payload is None:
        return []
    try:
        spot, contracts = parse_chain(ticker, payload)
    except (KeyError, IndexError, TypeError, ValueError):
        return []
    if spot <= 0 or len(contracts) < 20:
        return []

    closes = fetch_history(ticker)
    rv20 = realized_vol(closes, 20)
    rv60 = realized_vol(closes, 60)
    rv_clean = realized_vol(closes, 20, drop_largest=1)

    score_value, _ = trend_score(values)
    if abs(score_value) < 1.5:
        return []
    atr = float(values.get("ATR") or spot * 0.02)
    kind = "call" if score_value >= 0 else "put"

    results = []
    for target in (TARGET_DTE, SECONDARY_DTE):
        for expiry in nearest_expiries(contracts, target):
            atm_iv = atm_iv_for(contracts, expiry, spot)
            if atm_iv <= 0:
                continue
            for contract in choose_strikes(contracts, spot, kind, expiry, atr):
                candidate = evaluate_contract(contract, spot, atm_iv, rv20, rv60, rv_clean,
                                              closes, abs(score_value))
                if candidate is not None:
                    results.append(candidate)
    return results


def run_scan() -> list[Candidate]:
    tickers = load_universe(SCRIPTS_DIR / "sp500_universe.txt")
    print(f"universe: {len(tickers)} tickers")
    technicals = fetch_technicals(tickers)
    print(f"technicals matched: {len(technicals)}")

    liquid = {}
    for ticker, values in technicals.items():
        close = float(values["close"])
        volume = float(values.get("volume") or 0)
        cap = float(values.get("market_cap_basic") or 0)
        if close * volume < MIN_DOLLAR_VOLUME or cap < 5e9:
            continue
        liquid[ticker] = values
    print(f"liquid after floor: {len(liquid)}")

    collected: list[Candidate] = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(analyze_ticker, ticker, values): ticker
                   for ticker, values in liquid.items()}
        done = 0
        for future in futures:
            done += 1
            try:
                collected.extend(future.result())
            except Exception as error:                      # noqa: BLE001 - log and continue
                print(f"  fail {futures[future]}: {error}")
            if done % 50 == 0:
                print(f"  scanned {done}/{len(futures)}")

    print(f"raw candidates: {len(collected)}")
    return collected


def empirical_payoff_stats(spot: float, strikes: tuple[float, float], kind: str,
                           debit: float, moves: list[float]) -> tuple[float, float, float]:
    """(P(profit), EV multiple, P75 multiple) for a vertical debit spread."""
    lower, upper = strikes
    intrinsic_values = [spread_intrinsic(spot * (1 + move), lower, upper, kind) for move in moves]
    p_profit = sum(1 for value in intrinsic_values if value > debit) / len(intrinsic_values)
    ev_multiple = (sum(intrinsic_values) / len(intrinsic_values)) / debit if debit > 0 else 0
    ordered = sorted(value / debit for value in intrinsic_values) if debit > 0 else [0.0]
    return p_profit, ev_multiple, ordered[int(len(ordered) * 0.75)]


def spread_intrinsic(terminal: float, lower: float, upper: float, kind: str) -> float:
    if kind == "call":
        return min(max(terminal - lower, 0), upper - lower)
    return min(max(lower - terminal, 0), lower - upper)


@dataclass
class SpreadCandidate:
    ticker: str
    kind: str
    expiry: date
    dte: int
    long_strike: float
    short_strike: float
    debit: float
    max_profit: float
    rr: float
    breakeven: float
    p_profit: float
    ev_multiple: float
    p75_multiple: float
    open_interest: int
    score: float


def build_vertical(contracts: list[Contract], spot: float, kind: str, expiry: date,
                   atr: float, moves: list[float], ticker: str) -> SpreadCandidate | None:
    """Best 1-ATR-wide debit spread by probability-adjusted multiple."""
    same = [contract for contract in contracts
            if contract.kind == kind and contract.expiry == expiry and contract.bid > 0]
    if kind == "call":
        longs = [contract for contract in same if spot * 0.98 <= contract.strike <= spot + 0.5 * atr]
        shorts = [contract for contract in same if contract.strike > spot + 0.8 * atr]
    else:
        longs = [contract for contract in same if spot - 0.5 * atr <= contract.strike <= spot * 1.02]
        shorts = [contract for contract in same if contract.strike < spot - 0.8 * atr]
    if not longs or not shorts:
        return None

    best: SpreadCandidate | None = None
    for long_leg in longs:
        for width in (0.5 * atr, 1.0 * atr, 1.5 * atr):
            target = long_leg.strike + width if kind == "call" else long_leg.strike - width
            short_leg = min(shorts, key=lambda contract: abs(contract.strike - target))
            strike_gap = abs(short_leg.strike - long_leg.strike)
            if strike_gap < atr * 0.3:
                continue
            debit = long_leg.ask - short_leg.bid
            if debit <= 0 or debit >= strike_gap:
                continue
            if long_leg.open_interest < MIN_OPEN_INTEREST or short_leg.open_interest < MIN_OPEN_INTEREST:
                continue
            max_profit = strike_gap - debit
            rr = max_profit / debit
            if rr < 1.0:
                continue
            p_profit, ev_multiple, p75 = empirical_payoff_stats(
                spot, (long_leg.strike, short_leg.strike), kind, debit, moves)
            score = ev_multiple * 8 + p_profit * 12 + min(rr, 4.0) + min(short_leg.open_interest, 5000) / 1000
            candidate = SpreadCandidate(
                ticker=ticker, kind=kind, expiry=expiry, dte=long_leg.dte,
                long_strike=long_leg.strike, short_strike=short_leg.strike, debit=debit,
                max_profit=max_profit, rr=rr,
                breakeven=(long_leg.strike + debit if kind == "call" else long_leg.strike - debit),
                p_profit=p_profit, ev_multiple=ev_multiple, p75_multiple=p75,
                open_interest=min(long_leg.open_interest, short_leg.open_interest), score=score,
            )
            if best is None or candidate.score > best.score:
                best = candidate
    return best


def scan_verticals(ticker: str, values: dict) -> list[SpreadCandidate]:
    payload = fetch_cboe_chain(ticker)
    if payload is None:
        return []
    try:
        spot, contracts = parse_chain(ticker, payload)
    except (KeyError, IndexError, TypeError, ValueError):
        return []
    closes = fetch_history(ticker)
    if spot <= 0 or len(closes) < 300:
        return []
    score_value, _ = trend_score(values)
    if abs(score_value) < 1.5:
        return []
    kind = "call" if score_value >= 0 else "put"
    atr = float(values.get("ATR") or spot * 0.02)
    results = []
    for target in (TARGET_DTE, SECONDARY_DTE):
        for expiry in nearest_expiries(contracts, target):
            horizon = max(1, round((expiry - date.today()).days * 5 / 7))
            moves = empirical_forward_moves(closes, horizon)
            if not moves:
                continue
            candidate = build_vertical(contracts, spot, kind, expiry, atr, moves, ticker)
            if candidate is not None:
                results.append(candidate)
    return results


def rank(candidates: list[Candidate], top_n: int = 15, min_ev: float = 1.0) -> list[Candidate]:
    deduped: dict[tuple[str, str], Candidate] = {}
    for candidate in candidates:
        if candidate.ev_multiple < min_ev:
            continue
        key = (candidate.ticker, candidate.kind)
        if key not in deduped or candidate.total_score > deduped[key].total_score:
            deduped[key] = candidate
    return sorted(deduped.values(), key=lambda candidate: candidate.total_score,
                  reverse=True)[:top_n]


def format_row(index: int, candidate: Candidate) -> str:
    return (
        f"| {index} | {candidate.ticker} | {candidate.kind.upper()} | {candidate.expiry} "
        f"({candidate.dte}d) | {candidate.strike:.1f} | ${candidate.cost:.0f} | "
        f"{candidate.breakeven:.1f} ({(candidate.breakeven / candidate.spot - 1) * 100:+.1f}%) | "
        f"{candidate.atm_iv * 100:.0f}% | {candidate.rv_clean * 100:.0f}% | "
        f"{candidate.p_profit_bs * 100:.0f}% | {candidate.p_profit_emp * 100:.0f}% | "
        f"{candidate.ev_multiple:.2f}x | {candidate.p75_multiple:.1f}x | "
        f"{candidate.p90_multiple:.1f}x | {candidate.open_interest} |"
    )


def main() -> None:
    started = time.time()
    candidates = run_scan()
    positive_ev = [candidate for candidate in candidates if candidate.ev_multiple >= 1.0]
    print(f"positive-EV candidates: {len(positive_ev)} / {len(candidates)}")
    budgets = (150, 300, 600, 1200)
    output = SCRIPTS_DIR / "sp500_options_rr_scan.json"
    output.write_text(json.dumps([candidate.__dict__ for candidate in candidates],
                                 default=str, indent=1))

    header = (
        "| # | Ticker | Side | Expiry | Strike | Cost | Breakeven | ATM IV | RVcln | "
        "P(prof) BS | P(prof) hist | EV mult | P75 | P90 | OI |\n"
        "|---|--------|------|--------|--------|------|-----------|--------|------|"
        "------------|--------------|---------|-----|-----|----|"
    )
    for budget in budgets:
        print(f"\n### Budget <= ${budget} per contract (EV >= 1.0 only)")
        print(header)
        affordable = [candidate for candidate in candidates if candidate.cost <= budget]
        for index, candidate in enumerate(rank(affordable, 8), start=1):
            print(format_row(index, candidate))

    print_vertical_table(candidates)
    print(f"\nelapsed: {time.time() - started:.1f}s -> {output}")


def print_vertical_table(candidates: list[Candidate]) -> None:
    """Defined-risk debit spreads on the strongest directional names."""
    shortlist = sorted({candidate.ticker for candidate in rank(candidates, 25)}, )
    technicals = fetch_technicals(sorted(shortlist))
    spreads: list[SpreadCandidate] = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(scan_verticals, ticker, values): ticker
                   for ticker, values in technicals.items()}
        for future in futures:
            try:
                spreads.extend(future.result())
            except Exception as error:                      # noqa: BLE001 - log and continue
                print(f"  spread fail {futures[future]}: {error}")

    spreads.sort(key=lambda candidate: candidate.ev_multiple, reverse=True)
    print("\n### Debit spreads (defined risk, EV >= 1.0)")
    print("| # | Ticker | Side | Expiry | Long/Short | Debit | MaxProfit | R:R | Breakeven | "
          "P(profit) | EV mult | P75 | OI |")
    print("|---|--------|------|--------|------------|-------|-----------|-----|-----------|"
          "-----------|---------|-----|----|")
    shown = 0
    for candidate in spreads:
        if candidate.ev_multiple < 1.0:
            continue
        shown += 1
        print(f"| {shown} | {candidate.ticker} | {candidate.kind.upper()} | {candidate.expiry} "
              f"({candidate.dte}d) | {candidate.long_strike:.1f}/{candidate.short_strike:.1f} | "
              f"${candidate.debit * 100:.0f} | ${candidate.max_profit * 100:.0f} | "
              f"{candidate.rr:.1f}:1 | {candidate.breakeven:.1f} | "
              f"{candidate.p_profit * 100:.0f}% | {candidate.ev_multiple:.2f}x | "
              f"{candidate.p75_multiple:.1f}x | {candidate.open_interest} |")
        if shown >= 10:
            break
    if shown == 0:
        print("(none — every spread priced at or below fair value)")


if __name__ == "__main__":
    main()
