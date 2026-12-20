"""Compact recent-bar dump for the 2026-11-18 expert panel.

Prints the last N daily bars per ticker so the panel can read structure:
date, O/H/L/C, volume and % change.
"""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")

from _panel_data_1118 import TICKERS, fetch_bars  # noqa: E402

BAR_COUNTS = {"ZS": 25, "AMZN": 12, "GEV": 15, "MKSI": 15, "OPEN": 12, "SPY": 8}


def print_bars(ticker, exchanges, bar_count):
    bars, source = fetch_bars(ticker, exchanges)
    recent = bars.tail(bar_count)
    print(f"\n### {ticker} (last {bar_count} daily bars, src={source})")
    print("date        open    high    low     close   chg%    volume")
    for date, row in recent.iterrows():
        close = float(row["close"])
        change = (close / float(bars["close"].shift(1).loc[date]) - 1) * 100
        print(f"{str(date)[:10]}  {float(row['open']):7.2f} {float(row['high']):7.2f} "
              f"{float(row['low']):7.2f} {close:7.2f} {change:+6.2f}  {int(row['volume']):>10,}")


def main():
    for ticker, exchanges in TICKERS.items():
        try:
            print_bars(ticker, exchanges, BAR_COUNTS[ticker])
        except Exception as exc:  # noqa: BLE001
            print(f"\n### {ticker} FAILED: {exc}")


if __name__ == "__main__":
    main()
