#!/usr/bin/env python3
"""One-off: snapshot all 17 monitor tickers for the FAST-mode intraday table."""
import json
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
import monitor_entries as monitor  # noqa: E402

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
           "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN"]
SCALAR_TYPES = (int, float, str, bool, type(None))
SNAPSHOT_PATH = "/tmp/snap.json"


def summarize(ticker, analysis):
    print(f"{ticker:5s} px={analysis['price']!s:>9} chg={analysis['chg_pct']!s:>7} "
          f"rsi={analysis['rsi14']!s:>5} vol={analysis['vol_ratio']!s:>5} "
          f"sma20={analysis['sma20']!s:>9} sma50={analysis['sma50']!s:>9} "
          f"sma100={analysis['sma100']!s:>9} regime={analysis['regime']!s:>10} "
          f"5d={analysis['red_days_5']}R/{analysis['green_days_5']}G "
          f"atr={analysis['atr14']!s:>6} hi3m={analysis['high_3m']!s:>9}")


def main():
    rows = {}
    for ticker in TICKERS:
        try:
            analysis = monitor.analyze_ticker(ticker)
        except Exception as exc:
            print(ticker, "ERROR", exc)
            continue
        if not analysis:
            print(ticker, "NO DATA")
            continue
        rows[ticker] = analysis
        summarize(ticker, analysis)

    flat_rows = {ticker: {key: value for key, value in analysis.items()
                          if isinstance(value, SCALAR_TYPES)}
                 for ticker, analysis in rows.items()}
    with open(SNAPSHOT_PATH, "w") as handle:
        json.dump(flat_rows, handle, indent=1)


if __name__ == "__main__":
    main()
