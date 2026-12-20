"""Cross-check the TradingView-derived prices against Yahoo's live quote meta."""
import json
import urllib.request

SYMBOLS = ["ZS", "AMZN", "GOOG", "CRWV", "FBK"]

for symbol in SYMBOLS:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1d&interval=5m"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            meta = json.loads(response.read())["chart"]["result"][0]["meta"]
        print(symbol, meta.get("regularMarketPrice"), meta.get("chartPreviousClose"))
    except Exception as exc:
        print(symbol, "fail", exc)
