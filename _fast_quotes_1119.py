#!/usr/bin/env python3
"""FAST-mode quote cross-check: Yahoo v8 chart meta for gate + position tickers."""
import json
import urllib.request
from datetime import datetime, timezone, timedelta

HEADERS = {"User-Agent": "Mozilla/5.0"}
WATCH_TICKERS = ["SPY", "AMZN", "MKSI", "ZS", "GDDY", "GEV", "OPEN"]


def fetch_quote(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1d&interval=5m"
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.load(response)
    meta = payload["chart"]["result"][0]["meta"]
    price = meta.get("regularMarketPrice")
    previous_close = meta.get("chartPreviousClose") or meta.get("previousClose")
    change_pct = None
    if price and previous_close:
        change_pct = round((price / previous_close - 1) * 100, 2)
    return {
        "symbol": symbol,
        "price": price,
        "previous_close": previous_close,
        "change_pct": change_pct,
        "day_high": meta.get("regularMarketDayHigh"),
        "day_low": meta.get("regularMarketDayLow"),
        "volume": meta.get("regularMarketVolume"),
    }


def main():
    now_ict = datetime.now(timezone(timedelta(hours=7)))
    print(f"ICT now: {now_ict:%Y-%m-%d %H:%M}")
    print(f"ET  now: {now_ict - timedelta(hours=12):%Y-%m-%d %H:%M}")
    for symbol in WATCH_TICKERS:
        try:
            print(fetch_quote(symbol))
        except Exception as error:  # noqa: BLE001 - one bad symbol must not stop the check
            print(f"{symbol} ERROR {error}")


if __name__ == "__main__":
    main()
