"""VIX 20-day context check for the 01 Dec 2026 review."""
import json
import urllib.request


def yahoo_daily(sym):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}"
           f"?range=3mo&interval=1d")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())


def closes_of(payload):
    result = payload["chart"]["result"][0]
    quotes = result["indicators"]["quote"][0]
    return [c for c in quotes["close"] if c is not None]


for symbol in ("^VIX", "SPY"):
    closes = closes_of(yahoo_daily(symbol))
    sma20 = sum(closes[-20:]) / 20
    print(f"{symbol}: last={closes[-1]:.2f} prev={closes[-2]:.2f} "
          f"sma20={sma20:.2f} sma50={sum(closes[-50:]) / 50:.2f} "
          f"5d={[round(c, 2) for c in closes[-5:]]}")
