#!/usr/bin/env python3
"""Wilder RSI14 + ATR14 cross-check for the 30 Nov review names (TV data)."""
import sys

sys.path.insert(0, '/root/.hermes/profiles/trader/scripts')
import monitor_entries as me


def wilder_rsi(closes, period=14):
    if len(closes) < period + 2:
        return None
    deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
    gain = sum(d for d in deltas[:period] if d > 0) / period
    loss = -sum(d for d in deltas[:period] if d < 0) / period
    for d in deltas[period:]:
        gain = (gain * (period - 1) + max(d, 0)) / period
        loss = (loss * (period - 1) + max(-d, 0)) / period
    if loss == 0:
        return 100.0
    rs = gain / loss
    return round(100 - 100 / (1 + rs), 1)


def wilder_atr(highs, lows, closes, period=14):
    if len(closes) < period + 1:
        return None
    trs = [max(highs[i] - lows[i], abs(highs[i] - closes[i - 1]), abs(lows[i] - closes[i - 1]))
           for i in range(1, len(closes))]
    atr = sum(trs[:period]) / period
    for tr in trs[period:]:
        atr = (atr * (period - 1) + tr) / period
    return round(atr, 2)


for ticker in ["GDDY", "GEV", "ACMR", "CRWV", "FBK", "AMZN", "WTM"]:
    chart = me.fetch_tv_chart(ticker, "6mo", "1d")
    if not chart:
        print(f"{ticker}: TV FAIL")
        continue
    closes, highs, lows, volumes, ts, meta = me.extract_series(chart)
    print(f"{ticker}: Wilder RSI14 {wilder_rsi(closes)} | ATR14 {wilder_atr(highs, lows, closes)} | "
          f"last close {closes[-1]:.2f} | bars {len(closes)}")
