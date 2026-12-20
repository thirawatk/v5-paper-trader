"""Session-so-far check for open positions (Yahoo 5m bars, today only)."""
import json
import urllib.request

SYMBOLS = ["ZS", "AMZN"]


def fetch_session(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1d&interval=5m"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.loads(response.read())["chart"]["result"][0]


for symbol in SYMBOLS:
    result = fetch_session(symbol)
    meta = result["meta"]
    quote = result["indicators"]["quote"][0]
    highs = [h for h in quote["high"] if h is not None]
    lows = [l for l in quote["low"] if l is not None]
    print(f"{symbol}: last {meta.get('regularMarketPrice')} | prev {meta.get('chartPreviousClose')} | "
          f"open {meta.get('regularMarketOpen')} | day high {max(highs) if highs else '-'} | "
          f"day low {min(lows) if lows else '-'} | bars {len(highs)}")
