"""Intraday session levels for the names that need a live decision.

Yahoo v8 chart with 5-minute bars: prints today's running OHLC, last trade and
the previous close, so the alert can quote an executable level instead of the
stale closed-bar values the TV scanner still returns at the open.
"""
import json
import urllib.request

TICKERS = ["SPY", "AMZN", "ZS", "MKSI", "GEV", "OPEN"]
CHART_URL = ("https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
             "?range=1d&interval=5m&includePrePost=false")
REQUEST_HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}


def session_levels(ticker):
    """Return today's running open/high/low/last plus the previous close."""
    request = urllib.request.Request(CHART_URL.format(ticker=ticker), headers=REQUEST_HEADERS)
    with urllib.request.urlopen(request, timeout=15) as response:
        payload = json.load(response)
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    meta = result["meta"]
    opens = [value for value in quote["open"] if value is not None]
    highs = [value for value in quote["high"] if value is not None]
    lows = [value for value in quote["low"] if value is not None]
    closes = [value for value in quote["close"] if value is not None]
    volumes = [value for value in quote["volume"] if value is not None]
    return {
        "prev_close": meta.get("chartPreviousClose"),
        "open": opens[0] if opens else None,
        "high": max(highs) if highs else None,
        "low": min(lows) if lows else None,
        "last": closes[-1] if closes else None,
        "volume": sum(volumes),
        "market_state": meta.get("marketState"),
    }


def main():
    print(f"{'TICKER':7s} {'PREV':>9s} {'OPEN':>9s} {'HIGH':>9s} {'LOW':>9s} "
          f"{'LAST':>9s} {'CHG%':>7s} {'VOL':>12s} STATE")
    for ticker in TICKERS:
        try:
            levels = session_levels(ticker)
        except Exception as error:  # one bad symbol must not hide the rest
            print(f"{ticker:7s} ERROR {error}")
            continue
        prev_close = levels["prev_close"] or float("nan")
        last = levels["last"] if levels["last"] is not None else float("nan")
        change_pct = (last / prev_close - 1.0) * 100.0
        print(f"{ticker:7s} {prev_close:9.2f} {levels['open']:9.2f} {levels['high']:9.2f} "
              f"{levels['low']:9.2f} {last:9.2f} {change_pct:+7.2f} {levels['volume']:12,d} "
              f"{levels['market_state']}")


if __name__ == "__main__":
    main()
