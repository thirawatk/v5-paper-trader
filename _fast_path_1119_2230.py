#!/usr/bin/env python3
"""Verify SPY intraday path and AMZN day range from Yahoo 5m bars."""
import json
import urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0"}
SYMBOLS = ["SPY", "AMZN", "ZS"]


def fetch_bars(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1d&interval=5m"
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.load(response)
    result = payload["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    return [pair for pair in zip(timestamps, closes) if pair[1] is not None]


def main():
    for symbol in SYMBOLS:
        bars = fetch_bars(symbol)
        print(f"{symbol}: {len(bars)} bars, first={bars[0][1]:.2f} last={bars[-1][1]:.2f}")
        step = max(1, len(bars) // 8)
        sampled = [f"{close:.2f}" for _, close in bars[::step]]
        print("  path:", " → ".join(sampled + [f"{bars[-1][1]:.2f}"]))


if __name__ == "__main__":
    main()
