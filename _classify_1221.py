#!/usr/bin/env python3
"""Classify the 21 Dec 2026 board: for each name, is it within 2% of a live
trigger, has a gate just fired, or is it noise?"""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
with open(f"{SCRIPTS}/_bars_1221.json") as handle:
    bars = json.load(handle)

# Live trigger / gate per name (the level the desk is waiting on)
TRIGGERS = {
    "FBK": (44.55, "arm gate close > 44.55 (needs 4 legs)"),
    "AMZN": (257.78, "monitor dip entry top — R1 0.96 at that level"),
    "MRVL": (179.65, "SMA50 reclaim close > 179.65"),
    "GEV": (862.28, "monitor dip entry top"),
    "MKSI": (208.58, "SMA50 dip — plan retired"),
    "ACMR": (38.65, "re-arm gate on volume"),
    "AMKR": (32.65, "SMA20 hold / 6m low stop"),
    "CRWV": (53.14, "SMA50"),
    "NVDA": (139.39, "SMA20 reclaim close > 139.39"),
    "GOOG": (276.17, "SMA20 reclaim"),
    "RDDT": (111.83, "SMA50"),
    "GDDY": (101.44, "SMA20"),
    "ZS": (268.91, "monitor dip"),
    "BCC": (62.29, "SMA20 — 13% overhead"),
    "NVDU": (47.11, "SMA20"),
    "WTM": (2096.42, "SMA20 — 5% overhead"),
    "ITRN": (51.45, "SMA100"),
    "OPEN": (1.19, "close > 1.19 trigger"),
    "ON": (71.05, "sleeve entry 19 Dec"),
    "DXPE": (163.59, "sleeve entry 19 Dec"),
    "AVGO": (412.94, "sleeve TP2"),
    "MTZ": (178.28, "SMA50"),
    "GFS": (41.32, "SMA50"),
    "MCHP": (66.31, "SMA50"),
    "ADI": (378.47, "SMA50"),
    "TXN": (300.34, "20d high"),
    "VLO": (361.61, "20d high"),
}

print(f"{'tkr':6}{'close':>9}{'gate':>9}{'dist%':>8}{'ATR':>7}{'rsiW':>7}{'vol':>7}{'loc%':>7}  note")
for t, (gate, note) in TRIGGERS.items():
    r = bars[t]
    c = r["last"]["close"]
    atr = r["atr14"]
    print(f"{t:6}{c:9.2f}{gate:9.2f}{((gate/c-1)*100):+8.2f}{(gate-c)/atr:+7.2f}"
          f"{r['rsi_wilder']:7.1f}{r['vol_ratio']:7.2f}{r['close_loc_pct']:7.1f}  {note}")

print("\n=== WITHIN 2% OF A LIVE TRIGGER (actionable candidates) ===")
for t, (gate, note) in TRIGGERS.items():
    r = bars[t]
    c = r["last"]["close"]
    if abs(gate / c - 1) <= 0.02:
        print(f"{t:6} close={c:9.2f} gate={gate:9.2f} dist={((gate/c-1)*100):+.2f}%  {note}")

print("\n=== NAMES THAT MOVED >5% TODAY (structural print) ===")
for t, r in bars.items():
    if t == "SPY":
        continue
    if abs(r["chg_pct"]) >= 5.0:
        print(f"{t:6} chg={r['chg_pct']:+6.2f}%  rsiW={r['rsi_wilder']:5.1f}  "
              f"vol={r['vol_ratio']:4.2f}x  loc={r['close_loc_pct']:5.1f}%  "
              f"atr={r['atr14']:.2f}")
