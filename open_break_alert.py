#!/usr/bin/env python3
"""OPEN Break Alert — Opendoor Technologies price levels for an existing position.

Two levels, each firing at most once per ICT day until price leaves the band
and re-enters it:

  BREAK   OPEN <= $1.09  — the 52-week low. Under it the at-the-market equity
                           program issues more shares with every tick lower and
                           there is no support underneath.
  RECLAIM OPEN >= $1.44  — the 23 Nov open, from which the stock fell 12% in a
                           day. Above it the breakdown is being repaired.

Silent unless a level fires: this job never sends an "all OK" message.
Quote and levels only — no cost basis, P&L or share count is known or derived.
Stdlib only, no LLM anywhere in the path.

Run with --verbose for a local diagnostic (never used by cron).
"""
import json
import os
import sys
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Callable, Optional

ICT = timezone(timedelta(hours=7))
SYMBOL = "OPEN"
STATE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "open_break_alert_state.json")

BREAK_LEVEL = 1.09      # 52-week low, 27 Nov 2026
RECLAIM_LEVEL = 1.44    # 23 Nov 2026 open, source of the 12% one-day drop
MAX_QUOTE_AGE = timedelta(hours=20)   # older print = market closed / stale feed

SESSION_OPEN_MINUTE = 21 * 60 + 30    # 21:30 ICT: US cash open (winter)
SESSION_CLOSE_MINUTE = 4 * 60         # 04:00 ICT: US cash close
POST_CLOSE_MINUTE = 4 * 60 + 15       # 04:15 ICT: post-close confirmation check
SLOT_TOLERANCE_MIN = 3                # absorb scheduler lateness


@dataclass
class Quote:
    price: float
    previous_close: Optional[float]
    quoted_at: Optional[datetime]

    @property
    def day_move_pct(self) -> Optional[float]:
        if not self.previous_close:
            return None
        return (self.price - self.previous_close) / self.previous_close * 100.0

    def distance_pct(self, level: float) -> float:
        return (self.price - level) / level * 100.0


@dataclass
class Level:
    key: str
    label: str
    threshold: float
    detail: str
    is_hit: Callable[[Quote], bool]
    implication: str


class QuoteFetchError(RuntimeError):
    pass


def fetch_quote(symbol: str) -> Quote:
    """Last price and previous close from the Yahoo v8 daily chart.

    previous_close MUST be the second-to-last daily close. Yahoo's
    meta.chartPreviousClose is the close *before the whole window*
    (5 sessions back), which corrupts the single-day move.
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
        closes = [close for close in result["indicators"]["quote"][0]["close"]
                  if close is not None]
        previous_close = closes[-2] if len(closes) >= 2 else None
        market_time = meta.get("regularMarketTime")
        return Quote(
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


def alert_slots() -> tuple[int, ...]:
    """Minutes of day the job may alert: every 30 min 21:30-04:00, plus 04:15."""
    evening = range(SESSION_OPEN_MINUTE, 24 * 60, 30)
    overnight = range(0, SESSION_CLOSE_MINUTE + 1, 30)
    return (*evening, *overnight, POST_CLOSE_MINUTE)


ALERT_SLOTS = alert_slots()


def in_alert_window(now: datetime) -> bool:
    """True only inside a US cash session (ICT evenings Mon-Fri, tails Tue-Sat)."""
    weekday = now.weekday()                       # Monday == 0
    minute = now.hour * 60 + now.minute
    if not any(abs(minute - slot) <= SLOT_TOLERANCE_MIN for slot in ALERT_SLOTS):
        return False
    evening_leg = minute >= SESSION_OPEN_MINUTE and weekday <= 4
    overnight_leg = minute <= SESSION_CLOSE_MINUTE + SLOT_TOLERANCE_MIN and 1 <= weekday <= 5
    post_close_leg = (abs(minute - POST_CLOSE_MINUTE) <= SLOT_TOLERANCE_MIN
                      and 1 <= weekday <= 5)
    return evening_leg or overnight_leg or post_close_leg


LEVELS = [
    Level(
        key="break",
        label="BREAK",
        threshold=BREAK_LEVEL,
        detail=f"OPEN at/below ${BREAK_LEVEL:.2f} (52-week low)",
        is_hit=lambda quote: quote.price <= BREAK_LEVEL,
        implication=("ATM dilution worsens with every tick lower and the 52-week "
                     "low is the last support — no floor underneath."),
    ),
    Level(
        key="reclaim",
        label="RECLAIM",
        threshold=RECLAIM_LEVEL,
        detail=f"OPEN at/above ${RECLAIM_LEVEL:.2f} (23 Nov open)",
        is_hit=lambda quote: quote.price >= RECLAIM_LEVEL,
        implication=("Back above the 23 Nov open: the 12% breakdown day is being "
                     "repaired — first sign of demand absorbing supply."),
    ),
]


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
    """Fire on zone entry, and at most once per ICT day while the zone holds."""
    if not hit:
        return False
    entered_zone = not previous.get("in_zone", False)
    already_alerted_today = previous.get("last_alert_date") == today
    return entered_zone or not already_alerted_today


def check_levels(levels: list[Level], quote: Quote, today: str, state: dict) -> list[Level]:
    """Update per-level state; return the levels that should be reported now."""
    fired = []
    for level in levels:
        previous = state.get(level.key, {})
        hit = level.is_hit(quote)
        if should_alert(previous, hit, today):
            fired.append(level)
        state[level.key] = {
            "in_zone": hit,
            "last_alert_date": today if hit else None,
        }
    return fired


def format_day_move(quote: Quote) -> str:
    move = quote.day_move_pct
    return f"{move:+.2f}% on the day" if move is not None else "day move n/a"


def build_message(fired: list[Level], quote: Quote) -> str:
    """At most 4 lines: level, price, day move, distance to $1.09, implication."""
    if len(fired) == 1:
        heading = f"🔔 OPEN {fired[0].label} — {fired[0].detail}"
        implication = fired[0].implication
    else:
        labels = " + ".join(level.label for level in fired)
        heading = f"🔔 OPEN {labels} — threshold crossed"
        implication = " ".join(level.implication for level in fired)
    return "\n".join([
        heading,
        f"OPEN ${quote.price:.2f} | {format_day_move(quote)}",
        f"Distance to ${BREAK_LEVEL:.2f}: {quote.distance_pct(BREAK_LEVEL):+.2f}%",
        implication,
    ])


def describe_age(quote: Quote, now: datetime) -> str:
    if quote.quoted_at is None:
        return "age unknown"
    age = now - quote.quoted_at
    return f"age {age.total_seconds() / 3600:.1f}h"


def describe_previous_close(quote: Quote) -> str:
    if not quote.previous_close:
        return "Previous close: n/a"
    return f"Previous close: ${quote.previous_close:.2f} | {format_day_move(quote)}"


def print_diagnostic(now: datetime, quote: Quote, stale: bool, in_window: bool) -> None:
    print("OPEN Break Alert — diagnostic, nothing sent")
    print(f"Now ICT: {now:%Y-%m-%d %H:%M %a} | in window: {'yes' if in_window else 'no'}")
    print(f"Quote: {SYMBOL} ${quote.price:.2f} @ {quote.quoted_at:%Y-%m-%d %H:%M} ICT "
          f"({describe_age(quote, now)}){', STALE' if stale else ''}")
    print(describe_previous_close(quote))
    for level in LEVELS:
        verdict = "HIT" if level.is_hit(quote) else "not hit"
        print(f"Level {level.label} {level.detail}: {verdict} "
              f"(price {quote.distance_pct(level.threshold):+.2f}% vs level)")
    print("Verdict: silent"
          + ("" if in_window else " (outside alert window)")
          + (" (quote stale)" if stale else ""))


def main() -> int:
    verbose = "--verbose" in sys.argv[1:]
    now = datetime.now(ICT)
    try:
        quote = fetch_quote(SYMBOL)
    except QuoteFetchError as error:
        print(f"⚠ OPEN alert: quote fetch failed — {error}", file=sys.stderr)
        return 0

    stale = is_stale(quote, now)
    in_window = in_alert_window(now)

    if verbose:
        print_diagnostic(now, quote, stale, in_window)
        return 0

    if not in_window or stale:
        return 0   # closed market / outside session: never alert on an old print

    state = load_state()
    fired = check_levels(LEVELS, quote, now.date().isoformat(), state)
    save_state(state)

    if fired:
        print(build_message(fired, quote))
    return 0


if __name__ == "__main__":
    sys.exit(main())
