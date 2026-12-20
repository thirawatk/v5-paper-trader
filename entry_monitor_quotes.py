"""Quote + Wilder RSI14 + volume ratio for the core-18 entry-monitor book.

Used by the FAST-mode entry monitor to fill the summary table for names the
injected monitor output does not print in a given run.
"""
import json
import urllib.request

YAHOO_CHART_URL = (
    "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
    "?range=3mo&interval=1d"
)
USER_AGENT = {"User-Agent": "Mozilla/5.0"}
RSI_PERIOD = 14
VOLUME_LOOKBACK = 20


def fetch_daily_chart(ticker):
    request = urllib.request.Request(
        YAHOO_CHART_URL.format(ticker=ticker), headers=USER_AGENT
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def wilder_rsi(closes, period=RSI_PERIOD):
    """Wilder's smoothed RSI14 over a list of closes."""
    if len(closes) < period + 1:
        return None
    deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
    gains = [max(delta, 0.0) for delta in deltas]
    losses = [max(-delta, 0.0) for delta in deltas]
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for i in range(period, len(gains)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period
    if avg_loss == 0:
        return 100.0
    return 100.0 - (100.0 / (1.0 + avg_gain / avg_loss))


def volume_ratio(volumes, lookback=VOLUME_LOOKBACK):
    """Latest volume as a multiple of the trailing average."""
    if len(volumes) <= lookback or not volumes[-1]:
        return None
    trailing_average = sum(volumes[-lookback - 1:-1]) / lookback
    if not trailing_average:
        return None
    return volumes[-1] / trailing_average


def summarize_ticker(ticker):
    result = fetch_daily_chart(ticker)["chart"]["result"][0]
    meta = result["meta"]
    quote = result["indicators"]["quote"][0]
    closes = [c for c in quote["close"] if c is not None]
    volumes = [v for v in quote["volume"] if v is not None]

    price = meta.get("regularMarketPrice") or closes[-1]
    previous = closes[-2] if len(closes) >= 2 else None
    return {
        "ticker": ticker,
        "price": price,
        "change_pct": (price / previous - 1.0) * 100.0 if previous else 0.0,
        "rsi": wilder_rsi(closes),
        "volume_ratio": volume_ratio(volumes),
    }


def main():
    tickers = [
        "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
        "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
    ]
    print(f"{'TICKER':8}{'PRICE':>10}{'CHG%':>8}{'RSI':>8}{'VOL':>8}")
    for ticker in tickers:
        try:
            row = summarize_ticker(ticker)
            rsi = f"{row['rsi']:5.1f}" if row["rsi"] is not None else "--"
            vol = (
                f"{row['volume_ratio']:5.2f}x"
                if row["volume_ratio"] is not None
                else "--"
            )
            print(
                f"{row['ticker']:8}{row['price']:10.2f}"
                f"{row['change_pct']:8.2f}{rsi:>8}{vol:>8}"
            )
        except Exception as error:
            print(f"{ticker:8}{'FETCH FAILED':>26}  {error}")


if __name__ == "__main__":
    main()
