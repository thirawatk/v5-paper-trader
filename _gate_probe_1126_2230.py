"""Read-only SPY/VIX quote probe for the 22:30 ICT monitor fire."""
import json
import urllib.request

CHART_URL = (
    "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
    "?range=5d&interval=1d&includePrePost=false"
)


def fetch_last_quote(symbol: str) -> dict:
    request = urllib.request.Request(
        CHART_URL.format(symbol=symbol), headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.loads(response.read())
    result = payload["chart"]["result"][0]
    closes = [close for close in result["indicators"]["quote"][0]["close"] if close is not None]
    return {
        "regular_market_price": result["meta"].get("regularMarketPrice"),
        "last_daily_close": closes[-1] if closes else None,
        "market_time": result["meta"].get("regularMarketTime"),
    }


for ticker in ("SPY", "^VIX"):
    try:
        print(ticker, fetch_last_quote(ticker))
    except Exception as error:  # probe only: surface the failure, keep going
        print(ticker, "ERROR", type(error).__name__, error)
