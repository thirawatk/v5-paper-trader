#!/usr/bin/env python3
"""Confirm how the SPY gate opened and what each candidate's session actually looked like.

Answers: did SPY close above SMA20 for the first time in 9 sessions, was the bar a
volume event, and which names have closed through their trigger already.
"""
import json

import pandas as pd
import yfinance as yf

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
SESSIONS = 14

with open(f"{SCRIPTS}/_bars_1218.json") as handle:
    bars = json.load(handle)


def session_table() -> None:
    raw = yf.download("SPY", period="4mo", interval="1d", progress=False,
                      auto_adjust=False, group_by="ticker", threads=True)
    close = raw["SPY"]["Close"]
    high = raw["SPY"]["High"]
    low = raw["SPY"]["Low"]
    volume = raw["SPY"]["Volume"]
    sma20 = close.rolling(20).mean()
    frame = pd.DataFrame({
        "close": close,
        "sma20": sma20,
        "above": close > sma20,
        "close_loc_pct": (close - low) / (high - low) * 100,
        "vol_ratio": volume / volume.rolling(20).mean().shift(1),
    }).dropna()
    print("=== SPY LAST 12 SESSIONS ===")
    for index, row in frame.tail(SESSIONS).iterrows():
        print(f"{index.date()} close={row['close']:7.2f} sma20={row['sma20']:7.2f} "
              f"above={'YES' if row['above'] else ' no'} "
              f"loc={row['close_loc_pct']:5.1f}% volR={row['vol_ratio']:.2f}x")
    consecutive_above = 0
    for above in frame["above"].tail(SESSIONS)[::-1]:
        if not above:
            break
        consecutive_above += 1
    print(f"\nconsecutive closes above SMA20: {consecutive_above}")

    needed_sma20 = (frame["sma20"].iloc[-1] / frame["close"].iloc[-1] - 1) * 100
    print(f"still needs {needed_sma20:+.2f}% to hold SMA20 next session "
          f"(SMA20 rises each day)")


def breakout_hits() -> None:
    print("\n=== DID ANY NAME CLOSE THROUGH ITS GATE TODAY? ===")
    checks = [
        ("FBK", 44.55, "arm gate close > 44.55, needs >=1.2x and RSI(W) > 25"),
        ("ACMR", 38.65, "re-arm close > 38.65 on >=1.2x"),
        ("MRVL", 181.64, "SMA50 reclaim close > 181.64"),
        ("NVDA", 139.63, "SMA20 reclaim close > 139.63"),
        ("GOOG", 275.79, "SMA20 reclaim close > 275.79"),
        ("CRWV", 53.66, "SMA50 reclaim close > 53.66"),
        ("GEV", 820.89, "SMA50 reclaim close > 820.89"),
        ("OPEN", 1.19, "squeeze trigger close > 1.19 on >1.3x"),
        ("TRMB", 57.38, "SMA50 reclaim close > 57.38"),
    ]
    for ticker, level, label in checks:
        row = bars[ticker]
        passed = row["close"] > level
        volume_ok = row["vol_ratio"] >= 1.2
        print(f"{ticker:5} close={row['close']:9.2f} gate={level:9.2f} "
              f"CLOSED_ABOVE={'YES' if passed else ' no'} "
              f"vol={row['vol_ratio']:.2f}x {'volOK' if volume_ok else 'volFAIL'} "
              f"RSI(W)={row['rsi_wilder']:.1f} loc={row['close_loc_pct']:.1f}%  {label}")


def avgo_check() -> None:
    row = bars["AVGO"]
    print("\n=== AVGO SLEEVE — TP1 PROXIMITY ===")
    print(f"close={row['close']:.2f} tp1=381.91 gap={381.91 - row['close']:.2f} "
          f"({((381.91 / row['close']) - 1) * 100:+.2f}%) "
          f"tp2=412.94 gap={((412.94 / row['close']) - 1) * 100:+.2f}%")
    print(f"stop=329.40 dist={(row['close'] - 329.40) / row['atr14']:.2f} ATR "
          f"({((row['close'] / 329.40) - 1) * 100:.1f}% cushion)")
    print(f"RSI(W)={row['rsi_wilder']:.1f} closeLoc={row['close_loc_pct']:.1f}% "
          f"vol={row['vol_ratio']:.2f}x — overbought + wide-range up bar")


if __name__ == "__main__":
    session_table()
    breakout_hits()
    avgo_check()
