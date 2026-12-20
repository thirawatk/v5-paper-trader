"""Snapshot all 18 monitor tickers + SPY/VIX for the 01 Dec 2026 22:30 ICT intraday run.

Reuses monitor_entries.analyze_ticker so RSI/vol/SMA numbers match the injected
monitor output exactly (simple RSI, 20-day volume ratio, TV primary / Yahoo fallback).
"""
import json
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")

import monitor_entries as me  # noqa: E402

WATCHLIST = list(me.TICKERS.keys()) + ["SPY", "^VIX"]

FIELDS = (
    "ticker", "price", "chg_pct", "rsi14", "vol_ratio", "sma20", "sma50",
    "sma100", "regime", "atr14", "atr_pct", "macd_hist", "stoch_k",
)


def main():
    for ticker in WATCHLIST:
        try:
            assessment = me.analyze_ticker(ticker)
        except Exception as exc:  # keep the sweep alive on a single bad symbol
            print(json.dumps({"ticker": ticker, "error": str(exc)[:120]}))
            continue
        if not assessment:
            print(json.dumps({"ticker": ticker, "error": "no data"}))
            continue
        print(json.dumps({key: assessment.get(key) for key in FIELDS}))


if __name__ == "__main__":
    main()
