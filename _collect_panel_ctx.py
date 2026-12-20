#!/usr/bin/env python3
"""Collect fresh daily context for the 3-expert entry-monitor review.

Imports the monitor's own data layer so the panel sees exactly the prices the
monitor sees (TradingView primary, Yahoo fallback). Writes JSON to _panel_ctx.json.
"""
import json
import sys
from datetime import datetime, timezone

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
import monitor_entries as me

TICKERS = ["ZS", "AMZN", "MKSI", "OPEN", "ACMR", "CRWV", "SPY", "FBK", "GEV"]
OUT_PATH = "/root/.hermes/profiles/trader/scripts/_panel_ctx.json"
BAR_COUNT = 12

CONTEXT_FIELDS = (
    "price", "chg_pct", "rsi14", "stoch_k", "atr14", "atr_pct", "vol_ratio",
    "sma10", "sma20", "sma50", "sma100", "high_3m", "low_3m",
    "fib_382", "fib_50", "fib_618", "fib_786", "regime",
    "52w_low", "52w_high", "avg_vol_20", "last_vol", "macd_hist",
)


def _bar_date(stamps, index):
    if not stamps or index >= len(stamps):
        return "?"
    return datetime.fromtimestamp(stamps[index], tz=timezone.utc).strftime("%Y-%m-%d")


def _signed(value):
    return round(value, 2) if value is not None else None


def _value_at(series, index):
    """Read a value from an optional quote array, tolerating shorter/None arrays."""
    if not series or index >= len(series):
        return None
    return series[index]


def recent_bars(ticker):
    """Return the last BAR_COUNT daily OHLCV bars for candle/structure work."""
    raw = me.fetch_range(ticker, "6mo")
    if not raw:
        return []
    closes, highs, lows, volumes, stamps, _meta = me.extract_series(raw)
    if not closes:
        return []
    result = raw["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    opens = quote.get("open")  # TradingView feed returns no opens

    bars = []
    for index in range(max(0, len(closes) - BAR_COUNT), len(closes)):
        open_price = _value_at(opens, index)
        bars.append({
            "d": _bar_date(stamps, index),
            "o": _signed(open_price) if open_price is not None else None,
            "h": round(highs[index], 2),
            "l": round(lows[index], 2),
            "c": round(closes[index], 2),
            "v": int(volumes[index]) if volumes[index] else 0,
        })
    return bars


def summarize(ticker):
    analysis = me.analyze_ticker(ticker)
    if not analysis:
        return None
    summary = {key: analysis[key] for key in CONTEXT_FIELDS if key in analysis}
    summary["bars"] = recent_bars(ticker)
    return summary


def main():
    context = {}
    for ticker in TICKERS:
        try:
            summary = summarize(ticker)
        except Exception as exc:  # noqa: BLE001 - log and continue with other names
            print(f"ERR {ticker}: {exc}", file=sys.stderr)
            continue
        if summary is None:
            print(f"WARN {ticker}: no data returned", file=sys.stderr)
            continue
        context[ticker] = summary

    with open(OUT_PATH, "w") as handle:
        json.dump(context, handle, indent=1)
    print(f"wrote {OUT_PATH} tickers={list(context)}")


if __name__ == "__main__":
    main()
