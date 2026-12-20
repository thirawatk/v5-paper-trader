"""Quick quote probe for the gate benchmark and gap-day names. Standalone, read-only."""
import sys

import yfinance as yf

TICKERS = ["SPY", "QQQ", "NVDA", "AMZN", "ZS", "CRWV", "OPEN", "GEV", "MKSI", "ACMR"]


def read_quote(ticker):
    fast_info = yf.Ticker(ticker).fast_info
    last_price = float(fast_info.last_price)
    previous_close = float(fast_info.previous_close)
    percent_change = (last_price / previous_close - 1.0) * 100.0
    return last_price, previous_close, percent_change


def main():
    print(f"{'TICKER':<6} {'LAST':>10} {'PREV':>10} {'CHG%':>8}")
    for ticker in TICKERS:
        try:
            last_price, previous_close, percent_change = read_quote(ticker)
            print(f"{ticker:<6} {last_price:>10.2f} {previous_close:>10.2f} {percent_change:>8.2f}")
        except Exception as exc:  # the feed fails per-name, not fatally
            print(f"{ticker:<6} ERR {type(exc).__name__}: {str(exc)[:60]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
