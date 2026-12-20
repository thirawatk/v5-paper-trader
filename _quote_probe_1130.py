"""Verify last-session closes for the 18-ticker entry watchlist via Yahoo v8 chart."""
import json
import urllib.parse
import urllib.request
from datetime import datetime, timezone

HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=5d&interval=1d"
WATCHLIST = (
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
    "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
    "SPY", "^VIX",
)


def fetch_quote(ticker: str) -> dict:
    """Return last price, prior close and change percent for one symbol."""
    url = CHART_URL.format(ticker=urllib.parse.quote(ticker))
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=12) as response:
        meta = json.loads(response.read())["chart"]["result"][0]["meta"]
    price = meta.get("regularMarketPrice")
    prior = meta.get("previousClose") or meta.get("chartPreviousClose")
    change_pct = (price / prior - 1) * 100 if price and prior else None
    market_time = meta.get("regularMarketTime")
    return {
        "ticker": ticker,
        "price": price,
        "prior_close": prior,
        "change_pct": round(change_pct, 2) if change_pct is not None else None,
        "as_of_utc": datetime.fromtimestamp(market_time, timezone.utc).strftime("%m-%d %H:%M")
        if market_time
        else None,
    }


def main() -> None:
    for symbol in WATCHLIST:
        try:
            print(json.dumps(fetch_quote(symbol)))
        except Exception as exc:  # noqa: BLE001 - probe reports per-symbol failures
            print(json.dumps({"ticker": symbol, "error": str(exc)}))


if __name__ == "__main__":
    main()
