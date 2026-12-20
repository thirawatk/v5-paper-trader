#!/usr/bin/env python3
"""ZS Deal Alert — CrowdStrike merger-arbitrage levels for Zscaler.

CrowdStrike (CRWD) is acquiring Zscaler (ZS) for a FIXED 1.135 CRWD shares
per ZS share: no collar, no floor. ZS therefore trades as a claim on CRWD,
not as an independent equity. Four levels are watched; each fires at most
once per ICT calendar day until price leaves the band and re-enters it.

Silent unless a level fires (or a quote fetch fails). Stdlib only, no LLM.

Spread convention: (exchange_value - ZS) / ZS, i.e. the return left on the
table if the deal closes at the fixed ratio.
"""
import json
import os
import sys
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Callable, Optional

ICT = timezone(timedelta(hours=7))
STATE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "zs_deal_alert_state.json")

EXCHANGE_RATIO = 1.135          # CRWD shares received per ZS share (fixed)
ARB_CLOSED_TOLERANCE = 0.995    # ZS within 0.5% of exchange value = arb closed
UNDERWATER_CRWD = 200.32        # CRWD at which consideration = ZS 23 Nov mark
HEADLINE_RESTORED_CRWD = 229.44  # CRWD 22 Nov close; deal value $260.41
BREAK_RISK_ZS = 200.00          # market pricing deal failure
BREAK_RISK_SINGLE_DAY_DROP = 0.10
MAX_QUOTE_AGE = timedelta(hours=20)  # older quote = market closed / stale data


@dataclass
class Quote:
    symbol: str
    price: float
    previous_close: Optional[float]
    quoted_at: Optional[datetime]


@dataclass
class Level:
    key: str
    label: str
    detail: str
    is_hit: Callable[["Market"], bool]
    implication: str
    short_implication: str


@dataclass
class Market:
    zs: Quote
    crwd: Quote

    @property
    def exchange_value(self) -> float:
        return EXCHANGE_RATIO * self.crwd.price

    @property
    def spread_pct(self) -> float:
        return (self.exchange_value - self.zs.price) / self.zs.price * 100.0

    @property
    def single_day_drop(self) -> float:
        if not self.zs.previous_close:
            return 0.0
        return (self.zs.price - self.zs.previous_close) / self.zs.previous_close


class QuoteFetchError(RuntimeError):
    pass


def fetch_quote(symbol: str) -> Quote:
    """Last regular-session price and previous close from Yahoo v8 chart.

    previous_close MUST be the second-to-last daily close. Yahoo's
    meta.chartPreviousClose is the close *before the whole 5d window*
    (5 sessions back), which inflates the single-day move by ~4x.
    """
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
           f"?range=5d&interval=1d")
    request = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            payload = json.loads(response.read())
        result = payload["chart"]["result"][0]
        meta = result["meta"]
        price = meta.get("regularMarketPrice")
        if price is None:
            raise QuoteFetchError(f"no regularMarketPrice for {symbol}")
        closes = [c for c in result["indicators"]["quote"][0]["close"]
                  if c is not None]
        previous_close = closes[-2] if len(closes) >= 2 else None
        market_time = meta.get("regularMarketTime")
        return Quote(
            symbol=symbol,
            price=float(price),
            previous_close=previous_close,
            quoted_at=datetime.fromtimestamp(market_time, ICT) if market_time else None,
        )
    except QuoteFetchError:
        raise
    except Exception as error:
        raise QuoteFetchError(f"{symbol}: {error}") from error


def is_stale(quote: Quote, now: datetime) -> bool:
    if quote.quoted_at is None:
        return False
    return now - quote.quoted_at > MAX_QUOTE_AGE


LEVELS = [
    Level(
        key="arb_closed",
        label="ARB CLOSED",
        detail=f"ZS within {1 - ARB_CLOSED_TOLERANCE:.1%} of exchange value",
        is_hit=lambda m: m.zs.price >= m.exchange_value * ARB_CLOSED_TOLERANCE,
        implication="Discount has closed: holding ZS earns nothing beyond T-bills from here.",
        short_implication="arb premium gone",
    ),
    Level(
        key="underwater",
        label="UNDERWATER",
        detail=f"CRWD at/below ${UNDERWATER_CRWD:.2f}",
        is_hit=lambda m: m.crwd.price <= UNDERWATER_CRWD,
        implication="Consideration is worth less than ZS's 23 Nov mark; the premium is gone.",
        short_implication="consideration below ZS 23 Nov mark",
    ),
    Level(
        key="headline_restored",
        label="HEADLINE RESTORED",
        detail=f"CRWD at/above ${HEADLINE_RESTORED_CRWD:.2f}",
        is_hit=lambda m: m.crwd.price >= HEADLINE_RESTORED_CRWD,
        implication="Deal value back above $260.41; the arb spread has likely reopened.",
        short_implication="deal value back above $260.41",
    ),
    Level(
        key="break_risk",
        label="BREAK RISK",
        detail=(f"ZS at/below ${BREAK_RISK_ZS:.2f} or "
                f"-{BREAK_RISK_SINGLE_DAY_DROP:.0%} on the day"),
        is_hit=lambda m: (m.zs.price <= BREAK_RISK_ZS
                          or m.single_day_drop <= -BREAK_RISK_SINGLE_DAY_DROP),
        implication="Market is pricing deal failure — this is the acquirer-break scenario.",
        short_implication="market pricing deal failure",
    ),
]


def build_message(fired: list[Level], market: Market) -> str:
    """One message, never more than 4 lines: levels, prices, arbitrage, implication."""
    if len(fired) == 1:
        heading = f"🔔 ZS {fired[0].label} — {fired[0].detail}"
        implication = fired[0].implication
    else:
        labels = " + ".join(level.label for level in fired)
        heading = f"🔔 ZS {len(fired)} LEVELS — {labels}"
        implication = "; ".join(level.short_implication for level in fired) + "."
    return "\n".join([
        heading,
        f"ZS ${market.zs.price:.2f} | CRWD ${market.crwd.price:.2f}",
        (f"Exchange value ${market.exchange_value:.2f} (1.135 × CRWD) | "
         f"spread {market.spread_pct:+.2f}%"),
        implication,
    ])


def load_state() -> dict:
    if not os.path.exists(STATE_PATH):
        return {}
    try:
        with open(STATE_PATH) as state_file:
            return json.load(state_file)
    except (OSError, json.JSONDecodeError):
        return {}


def save_state(state: dict) -> None:
    temp_path = f"{STATE_PATH}.tmp"
    with open(temp_path, "w") as state_file:
        json.dump(state, state_file, indent=2, sort_keys=True)
    os.replace(temp_path, STATE_PATH)


def should_alert(previous: dict, hit: bool, today: str) -> bool:
    """Fire on zone entry, and at most once per day while the zone holds."""
    if not hit:
        return False
    entered_zone = not previous.get("in_zone", False)
    already_alerted_today = previous.get("last_alert_date") == today
    return entered_zone or not already_alerted_today


def check_levels(levels: list[Level], market: Market, today: str, state: dict) -> list[Level]:
    """Update per-level state; return the levels that should be reported now."""
    fired = []
    for level in levels:
        previous = state.get(level.key, {})
        hit = level.is_hit(market)
        if should_alert(previous, hit, today):
            fired.append(level)
        state[level.key] = {
            "in_zone": hit,
            "last_alert_date": today if hit else None,
        }
    return fired


def main() -> int:
    now = datetime.now(ICT)
    try:
        quotes = [fetch_quote("ZS"), fetch_quote("CRWD")]
    except QuoteFetchError as error:
        print(f"⚠ ZS deal alert: quote fetch failed — {error}")
        return 0

    if any(is_stale(quote, now) for quote in quotes):
        return 0  # market closed / stale data: never alert on an old print

    market = Market(zs=quotes[0], crwd=quotes[1])
    state = load_state()
    fired = check_levels(LEVELS, market, now.date().isoformat(), state)
    save_state(state)

    if fired:
        print(build_message(fired, market))
    return 0


if __name__ == "__main__":
    sys.exit(main())
