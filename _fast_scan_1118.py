"""Bulk snapshot of the monitored tickers + SPY benchmark via the TradingView scanner.

One POST returns price, %change, RSI, relative volume, SMAs, ATR, MACD and Stoch
for the whole watchlist, so the FAST-mode table needs no per-ticker requests.
"""
import json
import urllib.request

WATCHLIST = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
             "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
BENCHMARK_SYMBOLS = ["AMEX:SPY", "NASDAQ:SPY"]
SCANNER_URL = "https://scanner.tradingview.com/america/scan"
COLUMNS = ["close", "change", "RSI|14", "relative_volume_10d_calc", "volume",
           "SMA20", "SMA50", "SMA100", "ATR", "MACD.macd", "MACD.signal", "Stoch.K"]
SPY_RECLAIM_LEVEL = 732.71
OUTPUT_FILE = "/root/.hermes/profiles/trader/scripts/_fast_scan_1118.json"
EXCHANGES = ("NASDAQ", "NYSE", "AMEX")


def fetch_scan_rows():
    """Return {symbol: {column: value}} for the watchlist plus the benchmark."""
    payload = {
        "symbols": {"tickers": [f"NASDAQ:{t}" for t in WATCHLIST] + BENCHMARK_SYMBOLS,
                    "query": {"types": []}},
        "columns": COLUMNS,
    }
    request = urllib.request.Request(
        SCANNER_URL,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(request, timeout=25) as response:
        body = json.load(response)
    return {row["s"]: dict(zip(COLUMNS, row["d"])) for row in body.get("data", [])}


def find_quote(rows, ticker):
    """Resolve a ticker across exchanges; None when the scanner omitted it."""
    for exchange in EXCHANGES:
        quote = rows.get(f"{exchange}:{ticker}")
        if quote is not None:
            return quote
    return None


def macd_histogram(quote):
    """MACD line minus signal line, or None when either leg is unavailable."""
    if quote.get("MACD.macd") is None or quote.get("MACD.signal") is None:
        return None
    return quote["MACD.macd"] - quote["MACD.signal"]


def format_macd(quote):
    histogram = macd_histogram(quote)
    return f"{histogram:+7.2f}" if histogram is not None else f"{'n/a':>7s}"


def format_value(value, width, decimals, signed=False):
    """Format a scanner cell, tolerating the None the API returns for thin names."""
    if value is None:
        return f"{'n/a':>{width}}"
    sign = "+" if signed else ""
    return f"{value:{sign}{width}.{decimals}f}"


def print_quote(ticker, quote):
    print(f"{ticker:7s} {format_value(quote['close'], 10, 2)} "
          f"{format_value(quote['change'], 7, 2, signed=True)} "
          f"{format_value(quote['RSI|14'], 6, 1)} "
          f"{format_value(quote['relative_volume_10d_calc'], 6, 2)} "
          f"{format_value(quote['SMA20'], 9, 2)} {format_value(quote['SMA50'], 9, 2)} "
          f"{format_value(quote['SMA100'], 9, 2)} {format_value(quote['ATR'], 7, 2)} "
          f"{format_macd(quote)} {format_value(quote['Stoch.K'], 6, 1)}")


def print_spy_gate(rows):
    spy = find_quote(rows, "SPY")
    if spy is None:
        print("SPY MISSING")
        return
    gate = "OPEN" if spy["close"] > SPY_RECLAIM_LEVEL else "CLOSED"
    print(f"\nSPY close={spy['close']:.2f} chg={spy['change']:+.2f}% "
          f"rvol={spy['relative_volume_10d_calc']:.2f} SMA20={spy['SMA20']:.2f} "
          f"SMA50={spy['SMA50']:.2f} RSI={spy['RSI|14']:.1f}")
    print(f"SPY gate (reclaim ${SPY_RECLAIM_LEVEL:.2f}): {gate}")


def main():
    rows = fetch_scan_rows()
    print(f"{'TICKER':7s} {'CLOSE':>10s} {'CHG%':>7s} {'RSI':>6s} {'RVOL':>6s} "
          f"{'SMA20':>9s} {'SMA50':>9s} {'SMA100':>9s} {'ATR':>7s} {'MACDd':>7s} {'STOCH':>6s}")
    for ticker in WATCHLIST:
        quote = find_quote(rows, ticker)
        if quote is None:
            print(f"{ticker:7s} MISSING")
            continue
        print_quote(ticker, quote)
    print_spy_gate(rows)
    with open(OUTPUT_FILE, "w") as handle:
        json.dump(rows, handle, indent=1)


if __name__ == "__main__":
    main()
