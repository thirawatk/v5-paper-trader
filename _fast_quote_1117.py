"""Fetch daily closes for the 18 monitored tickers and derive the last completed session change."""
import json
import time
import urllib.request

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
           "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
URL = ("https://query1.finance.yahoo.com/v8/finance/chart/{t}"
       "?range=10d&interval=1d&includePrePost=false")
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}


def fetch_daily_bars(ticker):
    """Return (dates, closes) for the last two completed daily bars."""
    request = urllib.request.Request(URL.format(t=ticker), headers=HEADERS)
    payload = json.load(urllib.request.urlopen(request, timeout=12))
    result = payload["chart"]["result"][0]
    timestamps = result["timestamp"]
    raw_closes = result["indicators"]["quote"][0]["close"]
    pairs = [(ts, close) for ts, close in zip(timestamps, raw_closes) if close is not None]
    return pairs[-3:]


def main():
    quotes = {}
    for ticker in TICKERS:
        try:
            quotes[ticker] = fetch_daily_bars(ticker)
        except Exception as exc:  # network / rate limit — record and continue
            quotes[ticker] = exc
        time.sleep(0.4)

    for ticker in TICKERS:
        bars = quotes[ticker]
        if isinstance(bars, Exception):
            print(ticker, "ERR", str(bars)[:80])
            continue
        if len(bars) < 2:
            print(ticker, "INSUFFICIENT", bars)
            continue
        last_date, last_close = bars[-1]
        prev_close = bars[-2][1]
        change_percent = (last_close / prev_close - 1.0) * 100.0
        print(f"{ticker:5s} close={last_close:.2f} prev={prev_close:.2f} "
              f"chg={change_percent:+.2f}% bar={last_date}")


if __name__ == "__main__":
    main()
