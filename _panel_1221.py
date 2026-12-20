#!/usr/bin/env python3
"""Build the per-expert context pack for the 21 Dec 2026 04:30 ICT 3-expert panel.

One JSON file but every number is produced by code, never hand-copied.
"""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
RISK_UNIT = 73.27
CAP_4PCT = 293.07

with open(f"{SCRIPTS}/_bars_1221.json") as handle:
    bars = json.load(handle)

BOOK = {"positions": 0, "cash": 7326.71, "risk_unit": RISK_UNIT, "cap_4pct": CAP_4PCT}

SPY = bars["SPY"]
regime = {
    "close": SPY["last"]["close"],
    "chg_pct": SPY["chg_pct"],
    "rsi_wilder": SPY["rsi_wilder"],
    "atr14": SPY["atr14"],
    "close_loc_pct": SPY["close_loc_pct"],
    "vol_ratio": SPY["vol_ratio"],
    "sma20": SPY["sma20"],
    "sma50": SPY["sma50"],
    "sma100": SPY["sma100"],
    "ema200": SPY["ema200"],
    "vs_sma20_pct": round((SPY["last"]["close"] / SPY["sma20"] - 1) * 100, 2),
    "vs_sma50_pct": round((SPY["last"]["close"] / SPY["sma50"] - 1) * 100, 2),
    "vs_ema200_pct": round((SPY["last"]["close"] / SPY["ema200"] - 1) * 100, 2),
    "gate": "OPEN — 2nd consecutive close above SMA20; vol 1.64x (first >1.2x event of the bounce)",
}

# Actionable section for today: monitor sections actually injected + the sleeve.
# (ticker, monitor_verdict, entry, stop, tp1, tp2)
ACTIONABLE = [
    ("FBK", "no section emitted today — arm gate close > 44.55", 44.55, 42.54, 46.30, 48.20),
    ("AMZN", "UPTREND — entry on dip 257.78-252.35, stop 239.56, TP 275.34", 257.78, 239.56, 275.34, 290.00),
    ("MRVL", "BOUNCE/Risky — wait for SMA50 reclaim >179.65", 179.65, 158.77, 207.03, 225.00),
    ("GEV", "UPTREND — entry on dip 907.24-862.28, stop 776.63, TP 1052.78", 862.28, 776.63, 1052.78, 1100.00),
    ("MKSI", "UPTREND — entry 208.58 SMA50, stop 191.56, TP1 216.40, TP2 229.76", 208.58, 191.56, 216.40, 229.76),
    ("ACMR", "MONITOR — BOUNCE; testing SMA20 41.19", 38.65, 36.06, 41.58, 43.36),
    ("AMKR", "MONITOR — BOUNCE; testing SMA20 32.60", 32.65, 28.94, 36.85, 40.00),
    ("GOOG", "MONITOR — BOUNCE; testing psych 280, closed 278.61", 275.79, 255.82, 295.77, 319.35),
]

SLEEVE = [
    ("AVGO", "exited 18 Dec at TP1 381.91 (closed trade, +$6.14)", 353.27, 329.40, 381.91, 412.94),
    ("ON", "OPEN 1.1137 sh @ 71.05, 19 Dec, sl 66.45", 71.05, 66.45, 76.57, 82.55),
    ("DXPE", "OPEN 0.4554 sh @ 163.59, 19 Dec, sl 152.34", 163.59, 152.34, 177.09, 191.72),
]

pack = {"book": BOOK, "regime": regime, "actionable": [], "sleeve": [], "market_movers": []}

for ticker, verdict, entry, stop, tp1, tp2 in ACTIONABLE:
    r = bars[ticker]
    c = r["last"]["close"]
    atr = r["atr14"]
    risk = entry - stop
    r1 = (tp1 - entry) / risk
    r2 = (tp2 - entry) / risk
    pack["actionable"].append({
        "ticker": ticker,
        "monitor_verdict": verdict,
        "close": c,
        "chg_pct": r["chg_pct"],
        "rsi_wilder": r["rsi_wilder"],
        "atr14": atr,
        "atr_pct": r["atr_pct"],
        "close_loc_pct": r["close_loc_pct"],
        "vol_ratio": r["vol_ratio"],
        "sma20": r["sma20"],
        "sma50": r["sma50"],
        "sma100": r["sma100"],
        "high6m": r["high6m"],
        "low6m": r["low6m"],
        "high20": r["high20"],
        "low20": r["low20"],
        "entry": entry,
        "stop": stop,
        "tp1": tp1,
        "tp2": tp2,
        "risk_per_share": round(risk, 2),
        "R1": round(r1, 2),
        "p_be_pct": round(100 / (1 + r1), 1),
        "R2": round(r2, 2),
        "stop_atr": round(risk / atr, 2),
        "size_shares_at_1pct": round(RISK_UNIT / risk, 2),
        "notional_at_1pct": round(RISK_UNIT / risk * entry, 0),
        "cap_binds": bool(RISK_UNIT / risk * entry > CAP_4PCT),
        "entry_dist_from_close_pct": round((entry / c - 1) * 100, 2),
        "entry_dist_atr": round((entry - c) / atr, 2),
        "last12": r["bars_last12"],
        "note": "",
    })

for ticker, status, entry, stop, tp1, tp2 in SLEEVE:
    r = bars[ticker]
    c = r["last"]["close"]
    pack["sleeve"].append({
        "ticker": ticker, "status": status, "close": c, "chg_pct": r["chg_pct"],
        "rsi_wilder": r["rsi_wilder"], "atr14": r["atr14"],
        "close_loc_pct": r["close_loc_pct"], "vol_ratio": r["vol_ratio"],
        "entry": entry, "stop": stop, "tp1": tp1, "tp2": tp2,
        "stop_dist_atr": round((c - stop) / r["atr14"], 2),
        "to_tp2_pct": round((tp2 / c - 1) * 100, 2),
    })

for ticker in ("RDDT", "ZS", "CRWV", "OPEN", "TXN", "VLO"):
    r = bars[ticker]
    pack["market_movers"].append({
        "ticker": ticker, "close": r["last"]["close"], "chg_pct": r["chg_pct"],
        "rsi_wilder": r["rsi_wilder"], "vol_ratio": r["vol_ratio"],
        "close_loc_pct": r["close_loc_pct"], "atr14": r["atr14"],
        "sma20": r["sma20"], "sma50": r["sma50"],
    })

with open(f"{SCRIPTS}/_panel_1221.json", "w") as handle:
    json.dump(pack, handle, indent=1)

print("written _panel_1221.json")
for item in pack["actionable"]:
    print(f"{item['ticker']:5} close={item['close']:9.2f} R1={item['R1']:5.2f} "
          f"p_be={item['p_be_pct']:5.1f}% stopATR={item['stop_atr']:5.2f} "
          f"size={item['size_shares_at_1pct']:6.2f}sh ${item['notional_at_1pct']:7.0f} "
          f"dist={item['entry_dist_from_close_pct']:+6.2f}%")
