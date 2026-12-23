#!/usr/bin/env python3
"""Cross-checks for the 21 Dec panel: sizing under the 4% cap, sleeve arithmetic,
and the exact numbers the review will quote."""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
RISK_UNIT = 73.27
CAP_4PCT = 293.07

with open(f"{SCRIPTS}/_bars_1221.json") as handle:
    bars = json.load(handle)

print("=== INT-SHARE SIZING UNDER THE 4% CAP (whole shares, since fractional is not tradeable) ===")
for ticker, entry, stop, tp1, tp2 in [
    ("FBK", 44.55, 42.54, 46.30, 48.20),
    ("AMZN", 257.78, 239.56, 275.34, 290.00),
    ("MRVL", 179.65, 158.77, 207.03, 225.00),
    ("GEV", 862.28, 776.63, 1052.78, 1100.00),
    ("MKSI", 208.58, 191.56, 216.40, 229.76),
    ("ACMR", 38.65, 36.06, 41.58, 43.36),
    ("AMKR", 32.65, 28.94, 36.85, 40.00),
    ("GOOG", 275.79, 255.82, 295.77, 319.35),
]:
    risk = entry - stop
    full = RISK_UNIT / risk
    shares_bound_by_cap = int(CAP_4PCT // entry)
    shares = min(int(full), shares_bound_by_cap)
    notional = shares * entry
    risk_at_size = shares * risk
    print(f"{ticker:5} E{entry:9.2f} risk/sh={risk:8.2f} 1%unit={full:7.2f}sh "
          f"capAllows={shares_bound_by_cap}sh -> SIZE {shares}sh "
          f"${notional:8.2f} risk=${risk_at_size:7.2f} "
          f"({risk_at_size / RISK_UNIT * 100:5.1f}% of unit)")

print("\n=== SLEEVE OPEN POSITIONS (19 Dec entries) ===")
total_pnl = 0.0
for ticker, entry, shares, stop, tp1, tp2 in [
    ("ON", 71.05, 1.1137, 66.45, 76.57, 82.55),
    ("DXPE", 163.59, 0.4554, 152.34, 177.09, 191.72),
]:
    r = bars[ticker]
    c = r["last"]["close"]
    pnl = (c - entry) * shares
    total_pnl += pnl
    print(f"{ticker:5} close={c:9.2f} entry={entry:9.2f} sh={shares} P&L=${pnl:+7.2f} "
          f"({((c/entry-1)*100):+6.2f}%) stopATR={(c-stop)/r['atr14']:5.2f} "
          f"toTP1={((tp1/c-1)*100):+6.2f}% toTP2={((tp2/c-1)*100):+6.2f}%")
print(f"total open P&L = ${total_pnl:+.2f}")

print("\n=== WEDNESDAY QUESTION: SPY ABOVE SMA20 2 SESSIONS, VOL 1.64x ===")
spy = bars["SPY"]
print(f"SPY close={spy['last']['close']:.2f} sma20={spy['sma20']:.2f} "
      f"vs20={((spy['last']['close']/spy['sma20']-1)*100):+.2f}% "
      f"closeLoc={spy['close_loc_pct']:.1f}% vol={spy['vol_ratio']:.2f}x")
print("17 Dec: close 719.14 closeLoc 99.3% vol 1.15x -> 18 Dec: 727.39 closeLoc 92.3% vol 1.64x")
print(f"SPY 18 Dec range = {spy['last']['high'] - spy['last']['low']:.2f} "
      f"= {(spy['last']['high'] - spy['last']['low']) / spy['atr14']:.2f} ATR")

print("\n=== RDDT / CRWV / TXN — gate distances for the watch list ===")
for ticker, gate, label in [
    ("RDDT", 111.83, "SMA50"), ("RDDT", 109.10, "18 Dec high"),
    ("CRWV", 53.14, "SMA50"), ("CRWV", 56.93, "20d high"),
    ("TXN", 300.34, "20d high"), ("VLO", 361.61, "20d high"),
    ("MCHP", 66.31, "SMA50"), ("ADI", 378.47, "SMA50"),
    ("GDDY", 101.44, "SMA20"),
]:
    r = bars[ticker]
    c = r["last"]["close"]
    print(f"{ticker:5} close={c:9.2f} {gate:8.2f} {((gate/c-1)*100):+7.2f}% "
          f"{(gate-c)/r['atr14']:+6.2f} ATR  {label}")
