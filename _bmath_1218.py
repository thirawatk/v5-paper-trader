#!/usr/bin/env python3
"""R-multiple, breakeven probability, ATR-distance and measured-correlation math
for the 18 Dec 2026 04:30 ICT 3-expert panel.

Every number the panel quotes is produced here; no geometry is hand-built.
"""
import json

import numpy as np
import pandas as pd

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
RISK_UNIT = 73.27
CAP_4PCT = 293.07

with open(f"{SCRIPTS}/_bars_1218.json") as handle:
    bars = json.load(handle)

# name: (entry, stop, tp1, tp2) as currently proposed by the monitor / prior panel
PLANS = {
    "FBK": (44.55, 42.54, 46.30, 48.20),
    "ACMR": (38.65, 36.06, 41.58, 43.36),
    "GEV": (730.62, 684.66, 814.00, 869.93),
    "MKSI": (209.53, 191.86, 216.40, 229.76),
    "AMZN": (257.78, 239.62, 275.34, 290.00),
    "CRWV": (51.61, 46.50, 56.93, 60.00),
    "MRVL": (181.64, 158.77, 207.03, 225.00),
    "OPEN": (1.19, 0.92, 1.44, 1.64),
    "AMKR": (32.65, 28.94, 36.85, 40.00),
    "AVGO": (353.27, 329.40, 381.91, 412.94),
    "NVDA": (139.63, 118.25, 175.92, 198.25),
    "WTM": (1985.31, 1944.90, 2108.05, 2172.28),
    "ITRN": (51.45, 48.46, 55.43, 58.00),
    "TRMB": (56.38, 54.17, 57.94, 60.00),
    "EQIX": (1049.55, 1001.50, 1026.02, 1090.00),
    "GOOG": (275.29, 255.82, 295.77, 319.35),
    "RDDT": (100.53, 94.63, 112.81, 120.00),
    "GDDY": (98.83, 94.23, 101.45, 106.51),
    "ZS": (268.91, 255.73, 295.77, 320.00),
    "BCC": (55.16, 54.85, 62.76, 69.17),
    "NVDU": (44.38, 37.40, 47.62, 55.00),
}


def geometry_line(ticker: str, plan: tuple) -> str:
    entry, stop, tp1, tp2 = plan
    atr = bars[ticker]["atr14"]
    close = bars[ticker]["close"]
    risk = entry - stop
    if risk <= 0:
        return f"{ticker:5} INVALID — stop {stop} above entry {entry} = VOID"
    r1 = (tp1 - entry) / risk
    r2 = (tp2 - entry) / risk
    p_be = 100 / (1 + r1)
    stop_atr = risk / atr
    size = RISK_UNIT / risk
    notional = size * entry
    return (f"{ticker:5} entry={entry:9.2f} stop={stop:9.2f} tp1={tp1:9.2f} "
            f"R1={r1:5.2f} p_be={p_be:5.1f}% R2={r2:5.2f} "
            f"stopATR={stop_atr:4.2f} size={size:7.2f}sh notional={notional:8.0f} "
            f"capBind={'YES' if notional > CAP_4PCT else 'no'} "
            f"distFromClose={((entry / close - 1) * 100):+6.2f}%")


def prize_line(ticker: str) -> str:
    """Best-case stop: the 6m low or the nearest structural shelf."""
    row = bars[ticker]
    close = row["close"]
    atr = row["atr14"]
    stop = row["low6m"]
    risk = close - stop
    if risk <= 0:
        return f"{ticker:5} at/below 6m low {stop:.2f} — no valid stop"
    return (f"{ticker:5} close={close:8.2f} 6mLow={stop:8.2f} "
            f"risk={risk:8.2f} stopATR={risk / atr:5.2f} "
            f"size={RISK_UNIT / risk:7.2f}sh notional={RISK_UNIT / risk * close:8.0f}")


print("=== PLAN GEOMETRY (verified Wilder ATR) ===")
for ticker, plan in PLANS.items():
    print(geometry_line(ticker, plan))

print("\n=== STOP AT THE 6M LOW (deepest structural invalidation) ===")
for ticker in ["FBK", "ACMR", "GEV", "MKSI", "AMZN", "CRWV", "MRVL", "NVDA",
               "WTM", "ITRN", "RDDT", "GOOG", "ZS", "BCC", "TRMB", "EQIX"]:
    print(prize_line(ticker))

print("\n=== SPY GATE ===")
spy = bars["SPY"]
print(f"SPY close={spy['close']:.2f} RSI(W)={spy['rsi_wilder']:.1f} ATR={spy['atr14']:.2f} "
      f"sma20={spy['sma20']:.2f} sma50={spy['sma50']:.2f} ema200={spy['ema200']:.2f} "
      f"closeLoc={spy['close_loc_pct']:.1f}% vol={spy['vol_ratio']:.2f}x")
print(f"vs SMA20: {((spy['close'] / spy['sma20'] - 1) * 100):+.2f}%  "
      f"vs SMA50: {((spy['close'] / spy['sma50'] - 1) * 100):+.2f}%  "
      f"vs EMA200: {((spy['close'] / spy['ema200'] - 1) * 100):+.2f}%")

print("\n=== AVGO SLEEVE POSITION ===")
avgo = bars["AVGO"]
entry, shares, stop, tp1, tp2 = 353.27, 0.2144, 329.40, 381.91, 412.94
pnl = (avgo["close"] - entry) * shares
print(f"AVGO close={avgo['close']:.2f} entry={entry} shares={shares} "
      f"P&L=${pnl:+.2f} ({((avgo['close'] / entry - 1) * 100):+.2f}%) "
      f"stopDist={(avgo['close'] - stop) / avgo['atr14']:.2f} ATR "
      f"toTP1={(tp1 - avgo['close']):.2f} "
      f"gapeToTP1={((tp1 / avgo['close'] - 1) * 100):+.2f}%")
print(f"AVGO RSI(W)={avgo['rsi_wilder']:.1f} closeLoc={avgo['close_loc_pct']:.1f}% "
      f"vol={avgo['vol_ratio']:.2f}x ATR={avgo['atr14']:.2f}")

print("\n=== DISTANCE TO GATES FROM 18 DEC CLOSE ===")
gates = [
    ("FBK", 44.55, "close > 44.55 arm gate"),
    ("FBK", 46.30, "TP1 / 14 Dec high"),
    ("ACMR", 38.65, "re-arm close"),
    ("ACMR", 41.39, "SMA20"),
    ("GEV", 730.62, "green close trigger"),
    ("GEV", 820.89, "SMA50 reclaim"),
    ("MKSI", 209.53, "SMA50 dip entry"),
    ("CRWV", 53.66, "SMA50"),
    ("MRVL", 181.64, "SMA50 reclaim"),
    ("OPEN", 1.19, "close > 1.19 on 1.3x"),
    ("NVDA", 139.63, "SMA20 reclaim"),
    ("WTM", 2108.05, "SMA20"),
    ("RDDT", 112.81, "SMA50"),
    ("GOOG", 275.79, "SMA20"),
    ("ZS", 255.73, "SMA20 support"),
    ("BCC", 62.76, "SMA20"),
    ("GDDY", 101.45, "SMA20"),
    ("TRMB", 57.38, "SMA50"),
    ("EQIX", 1026.02, "SMA100"),
    ("ITRN", 51.06, "SMA100 / 51.45 close"),
]
for ticker, level, label in gates:
    close = bars[ticker]["close"]
    atr = bars[ticker]["atr14"]
    print(f"{ticker:5} close={close:9.2f} level={level:9.2f} "
          f"dist={((level / close - 1) * 100):+6.2f}%  "
          f"({(level - close) / atr:+5.2f} ATR)  {label}")

print("\n=== RVOL: IS THE SPY RECLAIM A VOLUME EVENT? ===")
print(f"SPY vol_ratio = {spy['vol_ratio']:.2f}x  closeLoc = {spy['close_loc_pct']:.1f}%  "
      f"RSI(W) = {spy['rsi_wilder']:.1f}")
print(f"SPY ATR {spy['atr14']:.2f} = {spy['atr_pct']:.2f}% of close")
