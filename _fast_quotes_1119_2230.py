#!/usr/bin/env python3
"""FAST-mode 22:30 ICT quote cross-check: Yahoo v8 chart meta for all 18 watch names + SPY."""
import json
import urllib.request
from datetime import datetime, timezone, timedelta

HEADERS = {"User-Agent": "Mozilla/5.0"}
TICKERS = [
    "SPY", "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
    "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
]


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
        "prev": previous_close,
        "chg%": change_pct,
        "high": meta.get("regularMarketDayHigh"),
        "low": meta.get("regularMarketDayLow"),
        "vol": meta.get("regularMarketVolume"),
    }


def main():
    now = datetime.now(timezone(timedelta(hours=7)))
    print(f"ICT now: {now:%Y-%m-%d %H:%M}  |  ET now: {now - timedelta(hours=12):%Y-%m-%d %H:%M}")
    for symbol in TICKERS:
        try:
            print(fetch_quote(symbol))
        except Exception as error:  # noqa: BLE001 - one bad symbol must not stop the check
            print(f"{symbol} ERROR {error}")


if __name__ == "__main__":
    main()
