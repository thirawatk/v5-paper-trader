#!/usr/bin/env python3
"""Regime check: SPY (gate), VIX, CRWD (ZS claim context) on the last completed session."""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
import monitor_entries as me

for ticker in ["SPY", "^VIX", "CRWD"]:
    data = me.fetch_range(ticker, "6mo")
    closes, highs, lows, volumes, _ts, _meta = me.extract_series(data) if data else (None,) * 6
    if not closes:
        print(ticker, "NO DATA")
        continue
    avg_volume = me.sma(volumes, 20)
    volume_ratio = f"{volumes[-1] / avg_volume:.2f}x" if avg_volume else "n/a"
    print(
        f"{ticker}: C {closes[-1]:.2f} chg {(closes[-1] / closes[-2] - 1) * 100:+.2f}% "
        f"RSI_s {me.rsi(closes, 14):.1f} vol {volume_ratio} "
        f"SMA20 {me.sma(closes, 20):.2f} SMA50 {me.sma(closes, 50):.2f} bars {len(closes)}"
    )
