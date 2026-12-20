"""Pull supplementary price context for VOO/VXUS to feed the LT DCA expert reviews.

Read-only helper for the long-term entry workflow. Fetches one year of daily bars
from Yahoo Finance v8 including volume, then prints the levels each expert needs
(RSI, moving averages, ranges, volume regime, lookback returns).

Indicator formulas mirror monitor_lt_entries.py so numbers stay consistent with
the alert report. Run with the hermes venv python3 (numpy/pandas live there).
"""

import json
import urllib.request

TICKERS = ("VOO", "VXUS")
YAHOO_CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=1y&interval=1d"
RETURN_LOOKBACKS = ((21, "1mo"), (63, "3mo"), (126, "6mo"))


def fetch_daily_bars(ticker):
    """Return a list of {close, high, low, volume} dicts, skipping null closes."""
    request = urllib.request.Request(
        YAHOO_CHART_URL.format(ticker=ticker),
        headers={"User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.loads(response.read())

    quote = payload["chart"]["result"][0]["indicators"]["quote"][0]
    bars = []
    for close, high, low, volume in zip(quote["close"], quote["high"], quote["low"], quote["volume"]):
        if close is None:
            continue
        bars.append({"close": close, "high": high or close, "low": low or close, "volume": volume or 0})
    return bars


def simple_moving_average(values, period):
    window = values[-period:]
    return sum(window) / len(window)


def exponential_moving_average(values, period):
    multiplier = 2 / (period + 1)
    average = sum(values[:period]) / period
    for value in values[period:]:
        average = (value - average) * multiplier + average
    return average


def relative_strength_index(closes, period=14):
    """Wilder-style simple RSI, identical to monitor_lt_entries.compute_rsi."""
    gains = losses = 0.0
    for index in range(len(closes) - period, len(closes)):
        change = closes[index] - closes[index - 1]
        gains += max(change, 0)
        losses += abs(min(change, 0))
    if losses == 0:
        return 100.0
    return 100 - 100 / (1 + gains / losses)


def mean_millions(volumes):
    return sum(volumes) / len(volumes) / 1e6


def print_volume_regime(bars):
    volumes = [bar["volume"] for bar in bars]
    last_ten = [round(v / 1e6, 1) for v in volumes[-10:]]
    print("last 10 vol(M):", last_ten)
    print(
        "avg vol 20d(M):", round(mean_millions(volumes[-20:]), 1),
        "avg vol 60d(M):", round(mean_millions(volumes[-60:]), 1),
    )


def print_ranges(bars):
    for window in (20, 60):
        highs = [bar["high"] for bar in bars[-window:]]
        lows = [bar["low"] for bar in bars[-window:]]
        print(f"{window}d high/low:", round(max(highs), 2), round(min(lows), 2))
    print(
        "52w high/low:",
        round(max(bar["high"] for bar in bars), 2),
        round(min(bar["low"] for bar in bars), 2),
    )


def print_moving_averages(closes):
    print(
        "RSI14:", round(relative_strength_index(closes), 1),
        "SMA20:", round(simple_moving_average(closes, 20), 2),
        "SMA50:", round(simple_moving_average(closes, 50), 2),
        "SMA100:", round(simple_moving_average(closes, 100), 2),
        "SMA200:", round(simple_moving_average(closes, 200), 2) if len(closes) >= 200 else "n/a",
        "EMA200:", round(exponential_moving_average(closes, 200), 2),
    )


def print_returns(closes):
    for bars, label in RETURN_LOOKBACKS:
        if len(closes) > bars:
            change = (closes[-1] / closes[-1 - bars] - 1) * 100
            print(f"ret {label}: {round(change, 2)}%")


def print_summary(ticker):
    bars = fetch_daily_bars(ticker)
    closes = [bar["close"] for bar in bars]
    print("==", ticker, "bars", len(closes))
    print("last 25 closes:", [round(close, 2) for close in closes[-25:]])
    print_volume_regime(bars)
    print_ranges(bars)
    print_moving_averages(closes)
    print_returns(closes)


for symbol in TICKERS:
    print_summary(symbol)
