#!/usr/bin/env python3
"""Verified Wilder RSI/ATR table, plan R-multiples, gate distances and measured
correlations for the 21 Dec 2026 04:30 ICT 3-expert panel.

Every number the panel quotes is produced here; no geometry is hand-built.
"""
import json
import math

import numpy as np

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
RISK_UNIT = 73.27
CAP_4PCT = 293.07

with open(f"{SCRIPTS}/_bars_1221.json") as handle:
    bars = json.load(handle)

BOARD = [
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
    "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
    "ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN", "VLO", "AVGO",
]

# name: (entry, stop, tp1, tp2) — monitor-proposed or last-panel levels
PLANS = {
    "AMZN": (257.78, 239.56, 275.34, 290.00),
    "MRVL": (179.65, 158.77, 207.03, 225.00),
    "GEV": (862.28, 776.63, 1052.78, 1100.00),
    "MKSI": (208.58, 191.56, 216.40, 229.76),
    "FBK": (44.55, 42.54, 46.30, 48.20),
    "ACMR": (38.65, 36.06, 41.58, 43.36),
    "CRWV": (53.14, 44.71, 56.93, 60.00),
    "NVDA": (139.39, 118.25, 175.92, 198.25),
    "GOOG": (275.79, 255.82, 295.77, 319.35),
    "RDDT": (111.83, 94.63, 120.00, 130.00),
    "GDDY": (101.44, 94.23, 106.51, 112.00),
    "OPEN": (1.19, 0.92, 1.44, 1.64),
    "AMKR": (32.65, 28.94, 36.85, 40.00),
    "ZS": (268.91, 255.73, 295.77, 320.00),
    "BCC": (55.16, 54.85, 62.76, 69.17),
    "NVDU": (44.38, 37.40, 47.62, 55.00),
    "WTM": (1985.31, 1944.90, 2108.05, 2172.28),
    "ITRN": (51.45, 48.46, 55.43, 58.00),
    "AVGO": (353.27, 329.40, 381.91, 412.94),
    "ON": (71.05, 66.45, 76.57, 82.55),
    "DXPE": (163.59, 152.34, 177.09, 191.72),
}


def geometry_line(ticker, plan):
    entry, stop, tp1, tp2 = plan
    atr = bars[ticker]["atr14"]
    close = bars[ticker]["close"] if "close" in bars[ticker] else bars[ticker]["last"]["close"]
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


def close_of(ticker):
    row = bars[ticker]
    return row["last"]["close"] if "last" in row else row["close"]


print("=== VERIFIED WILDER TABLE (monitor RSI discarded) ===")
print(f"{'tkr':6}{'close':>9}{'chg%':>8}{'rsiW':>7}{'atr':>8}{'atr%':>7}{'closeLoc':>9}{'vol':>7}"
      f"{'sma20':>9}{'sma50':>9}{'sma100':>9}")
for t in BOARD + ["SPY"]:
    r = bars[t]
    c = close_of(t)
    print(f"{t:6}{c:9.2f}{r['chg_pct']:8.2f}{r['rsi_wilder']:7.1f}{r['atr14']:8.2f}"
          f"{r['atr_pct']:7.2f}{r['close_loc_pct']:9.1f}{r['vol_ratio']:7.2f}"
          f"{r['sma20']:9.2f}{r['sma50']:9.2f}{r['sma100']:9.2f}")

print("\n=== PLAN GEOMETRY (verified Wilder ATR) ===")
for ticker, plan in PLANS.items():
    print(geometry_line(ticker, plan))

print("\n=== GATE DISTANCES FROM 21 DEC CLOSE ===")
gates = [
    ("FBK", 44.55, "arm gate close > 44.55"),
    ("FBK", 42.54, "16 Dec low / stop"),
    ("GOOG", 276.17, "SMA20"),
    ("GOOG", 280.00, "psychological"),
    ("AMZN", 257.78, "dip entry top"),
    ("AMZN", 255.14, "SMA20"),
    ("MRVL", 179.65, "SMA50 reclaim"),
    ("GEV", 817.26, "SMA50"),
    ("GEV", 862.28, "dip entry top"),
    ("MKSI", 208.58, "SMA50"),
    ("ACMR", 41.19, "SMA20"),
    ("AMKR", 32.60, "SMA20"),
    ("CRWV", 53.14, "SMA50"),
    ("NVDA", 139.39, "SMA20 reclaim"),
    ("RDDT", 111.83, "SMA50"),
    ("GDDY", 101.44, "SMA20"),
    ("ZS", 259.67, "SMA20"),
    ("BCC", 62.29, "SMA20"),
    ("ITRN", 51.04, "SMA100"),
    ("WTM", 2096.42, "SMA20"),
    ("OPEN", 1.19, "close > 1.19"),
    ("NVDU", 47.11, "SMA20"),
    ("ON", 71.05, "sleeve entry"),
    ("DXPE", 163.59, "sleeve entry"),
]
for ticker, level, label in gates:
    c = close_of(ticker)
    atr = bars[ticker]["atr14"]
    print(f"{ticker:6} close={c:9.2f} level={level:9.2f} "
          f"dist={((level / c - 1) * 100):+7.2f}%  ({(level - c) / atr:+6.2f} ATR)  {label}")

print("\n=== SPY REGIME GATE ===")
spy = bars["SPY"]
print(f"SPY close={close_of('SPY'):.2f} chg={spy['chg_pct']:+.2f}% RSI(W)={spy['rsi_wilder']:.1f} "
      f"ATR={spy['atr14']:.2f} ({spy['atr_pct']:.2f}%) closeLoc={spy['close_loc_pct']:.1f}% "
      f"vol={spy['vol_ratio']:.2f}x")
print(f"vs SMA20 {((close_of('SPY')/spy['sma20']-1)*100):+.2f}%  "
      f"vs SMA50 {((close_of('SPY')/spy['sma50']-1)*100):+.2f}%  "
      f"vs SMA100 {((close_of('SPY')/spy['sma100']-1)*100):+.2f}%  "
      f"vs EMA200 {((close_of('SPY')/spy['ema200']-1)*100):+.2f}%")

print("\n=== SLEEVE POSITIONS (job 6282d2f46c82 owns them) ===")
positions = [
    ("ON", 71.05, 1.1137, 66.45, 76.57, 82.55),
    ("DXPE", 163.59, 0.4554, 152.34, 177.09, 191.72),
]
for ticker, entry, shares, stop, tp1, tp2 in positions:
    r = bars[ticker]
    c = close_of(ticker)
    pnl = (c - entry) * shares
    print(f"{ticker:5} close={c:9.2f} entry={entry:9.2f} sh={shares} "
          f"P&L=${pnl:+7.2f} ({((c/entry-1)*100):+6.2f}%) "
          f"stopDist={(c-stop)/r['atr14']:5.2f} ATR toTP1={((tp1/c-1)*100):+6.2f}% "
          f"toTP2={((tp2/c-1)*100):+6.2f}% RSI(W)={r['rsi_wilder']:.1f} "
          f"closeLoc={r['close_loc_pct']:.1f}% vol={r['vol_ratio']:.2f}x")

print("\n=== MEASURED 10-SESSION CORRELATION MATRIX (SPY vs board) ===")
names = [t for t in BOARD if "ret10" in bars[t]]
matrix = {}
for t in names:
    x = np.array(bars[t]["ret10"], dtype=float)
    y = np.array(spy["ret10"], dtype=float)
    n = min(len(x), len(y))
    if n >= 5:
        matrix[t] = float(np.corrcoef(x[-n:], y[-n:])[0, 1])
for t in sorted(matrix, key=lambda k: -matrix[k]):
    print(f"SPY ~ {t:6} rho={matrix[t]:+.3f}")

print("\n=== PAIRWISE HIGH CORRELATIONS (same complex = one bet) ===")
pairs = []
for i, a in enumerate(names):
    for b in names[i + 1:]:
        xa = np.array(bars[a]["ret10"], dtype=float)
        xb = np.array(bars[b]["ret10"], dtype=float)
        n = min(len(xa), len(xb))
        if n >= 5:
            rho = float(np.corrcoef(xa[-n:], xb[-n:])[0, 1])
            if abs(rho) >= 0.80:
                pairs.append((rho, a, b))
for rho, a, b in sorted(pairs, reverse=True)[:25]:
    print(f"{a:6} ~ {b:6} rho={rho:+.3f}")

print("\n=== EFFECTIVE N (eigenvalues of the correlation matrix) ===")
valid = [t for t in names if "ret10" in bars[t]]
series = []
labels = []
for t in valid:
    x = np.array(bars[t]["ret10"], dtype=float)
    if len(x) >= 10:
        series.append(x[-10:])
        labels.append(t)
data = np.array(series)
corr = np.corrcoef(data)
eig = np.linalg.eigvalsh(corr)[::-1]
total = eig.sum()
eff_n = (total ** 2) / float(np.sum(eig ** 2))
print(f"names={len(labels)} eigenvalues top8={[round(float(v),2) for v in eig[:8]]}")
print(f"lambda1 share of variance = {eig[0]/total*100:.1f}%  effective N = {eff_n:.2f}")
