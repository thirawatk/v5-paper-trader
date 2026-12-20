#!/usr/bin/env python3
"""Pull the 18-ticker watchlist panel and dump a JSON snapshot for the 3-expert review.

Data source: monitor_entries.fetch_range (TradingView primary, Yahoo fallback), so the
numbers match what the monitor itself sees.
"""
import json
import sys
from datetime import datetime, timezone

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
import monitor_entries as me

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
           "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
OUT_PATH = "/root/.hermes/profiles/trader/scripts/_panel_1127.json"


def bar_date(timestamps, index):
    """UTC date string for a bar, or None when the feed has no timestamps."""
    if not timestamps:
        return None
    return datetime.fromtimestamp(int(timestamps[index]), tz=timezone.utc).strftime("%Y-%m-%d")


def wilder_rsi(closes, period=14):
    """Wilder-smoothed RSI, for comparison against the monitor's simple-average RSI."""
    if len(closes) < period + 1:
        return None
    gains = [max(closes[i] - closes[i - 1], 0.0) for i in range(1, len(closes))]
    losses = [max(closes[i - 1] - closes[i], 0.0) for i in range(1, len(closes))]
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for gain, loss in zip(gains[period:], losses[period:]):
        avg_gain = (avg_gain * (period - 1) + gain) / period
        avg_loss = (avg_loss * (period - 1) + loss) / period
    if avg_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def atr(closes, highs, lows, period=14):
    true_ranges = [
        max(highs[i] - lows[i], abs(highs[i] - closes[i - 1]), abs(lows[i] - closes[i - 1]))
        for i in range(len(closes) - period, len(closes))
    ]
    return sum(true_ranges) / period


def recent_bars(closes, highs, lows, volumes, timestamps, avg_vol20, count=5):
    bars = []
    for i in range(len(closes) - count, len(closes)):
        bars.append({
            "date": bar_date(timestamps, i),
            "open": round(closes[i - 1], 2) if i > 0 else None,
            "high": round(highs[i], 2),
            "low": round(lows[i], 2),
            "close": round(closes[i], 2),
            "vol_ratio": round(volumes[i] / avg_vol20, 2) if avg_vol20 else None,
        })
    return bars


def build_ticker_row(ticker):
    data = me.fetch_range(ticker, "6mo")
    if not data:
        return {"ticker": ticker, "error": "no data"}
    closes, highs, lows, volumes, timestamps, _meta = me.extract_series(data)
    if not closes or len(closes) < 20:
        return {"ticker": ticker, "error": "short series"}

    current = closes[-1]
    previous = closes[-2]
    avg_vol20 = me.sma(volumes, 20)
    atr14 = atr(closes, highs, lows)
    start_3m = max(0, len(closes) - 63)

    return {
        "ticker": ticker,
        "date": bar_date(timestamps, len(closes) - 1),
        "close": round(current, 2),
        "chg_pct": round((current / previous - 1) * 100, 2),
        "rsi_simple": round(me.rsi(closes, 14), 1),
        "rsi_wilder": round(wilder_rsi(closes), 1),
        "vol_ratio": round(volumes[-1] / avg_vol20, 2) if avg_vol20 else None,
        "sma20": round(me.sma(closes, 20), 2),
        "sma50": round(me.sma(closes, 50), 2) if len(closes) >= 50 else None,
        "sma100": round(me.sma(closes, 100), 2) if len(closes) >= 100 else None,
        "atr14": round(atr14, 2),
        "atr_pct": round(atr14 / current * 100, 2),
        "high_3m": round(max(highs[start_3m:]), 2),
        "low_3m": round(min(lows[start_3m:]), 2),
        "high_20d": round(max(highs[-20:]), 2),
        "low_20d": round(min(lows[-20:]), 2),
        "high_5d": round(max(highs[-5:]), 2),
        "low_5d": round(min(lows[-5:]), 2),
        "bars": recent_bars(closes, highs, lows, volumes, timestamps, avg_vol20),
    }


def main():
    rows = [build_ticker_row(ticker) for ticker in TICKERS]
    with open(OUT_PATH, "w") as handle:
        json.dump({"generated_utc": datetime.now(timezone.utc).isoformat(), "rows": rows}, handle, indent=1)

    for row in rows:
        if "error" in row:
            print(f"{row['ticker']:5s} ERROR {row['error']}")
            continue
        print(
            f"{row['ticker']:5s} {row['date']} C${row['close']:>9.2f} {row['chg_pct']:+6.2f}% "
            f"RSI {row['rsi_simple']:>5}/{row['rsi_wilder']:>5} vol {row['vol_ratio']:>5} "
            f"SMA20 {row['sma20']:>8} SMA50 {row['sma50']} SMA100 {row['sma100']} "
            f"ATR {row['atr14']} ({row['atr_pct']}%) 3M {row['low_3m']}-{row['high_3m']} "
            f"20d {row['low_20d']}-{row['high_20d']}"
        )
    print("WROTE", OUT_PATH)


if __name__ == "__main__":
    main()
