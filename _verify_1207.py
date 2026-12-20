#!/usr/bin/env python3
"""Verify Friday's close file matches the prior expert-review levels (regime gate drift)."""
import json

CONTEXT_PATH = "/root/.hermes/profiles/trader/scripts/_ctx_1207.json"

# Levels carried out of the 04 Dec 2026 FULL review
PRIOR_LEVELS = {
    "GOOG": {
        "gate": 292.46, "gate_volx": 1.3, "stop": 284.00,
        "tp1": 312.81, "tp2": 328.14,
    },
    "AMZN": {
        "pullback_lo": 255.50, "pullback_hi": 259.47, "stop": 251.15,
        "tp1": 267.74, "tp2": 275.34,
    },
    "AMKR": {
        "gate": 37.24, "gate_volx": 1.5, "stop": 34.44,
        "tp1": 42.36, "tp2": 48.31,
    },
    "ACMR": {
        "gate": 47.43, "gate_volx": 1.3, "stop": 44.90,
        "tp1": 55.00, "tp2": 57.83,
    },
    "CRWV": {
        "gate": 56.93, "gate_volx": 1.2, "stop": 52.11,
        "tp1": 63.65, "tp2": 64.33,
    },
    "GDDY": {
        "gate": 105.74, "gate_volx": 1.2, "stop": None,
        "tp1": None, "tp2": None,
    },
}

RISK_UNIT = 73.27
NOTIONAL_CAP = 293.07


def breakeven_probability(r_multiple: float) -> float:
    """Probability of TP1 hit needed for zero expectancy."""
    return 1.0 / (1.0 + r_multiple)


def one_share_geometry(price: float, stop: float, tp1: float, tp2: float) -> dict:
    stop_distance = price - stop
    r1 = (tp1 - price) / stop_distance
    r2 = (tp2 - price) / stop_distance
    return {
        "stop_dist": round(stop_distance, 2),
        "r1": round(r1, 2),
        "r2": round(r2, 2),
        "p_breakeven_r1": round(breakeven_probability(r1) * 100, 1),
        "risk_$": round(stop_distance, 2),
        "notional": price,
        "size_by_cap": int(NOTIONAL_CAP // price),
        "size_by_risk": int(RISK_UNIT // stop_distance) if stop_distance else 0,
    }


with open(CONTEXT_PATH) as handle:
    context = json.load(handle)

print("=== FRIDAY 04 DEC CLOSE vs PRIOR REVIEW LEVELS ===")
for ticker, levels in PRIOR_LEVELS.items():
    data = context[ticker]
    price = data["price"]
    print(f"\n{ticker}: close {price} (chg {data['chg%']:+.2f}%), RSIw {data['wilder_rsi14']}, "
          f"ATR {data['atr14']} ({data['atr%']}%), SMA20 {data['sma20']}, SMA50 {data['sma50']}")
    if "gate" in levels:
        gap = (levels["gate"] / price - 1) * 100
        print(f"  gate {levels['gate']} on >={levels['gate_volx']}x -> {gap:+.2f}% away")
    if "pullback_lo" in levels:
        inside = levels["pullback_lo"] <= price <= levels["pullback_hi"]
        print(f"  pullback zone {levels['pullback_lo']}-{levels['pullback_hi']} -> "
              f"{'INSIDE' if inside else 'out'} ({(levels['pullback_lo']/price-1)*100:+.2f}% to zone bottom)")
    if levels["stop"] is not None:
        geo = one_share_geometry(price, levels["stop"], levels["tp1"], levels["tp2"])
        print(f"  stop {levels['stop']} tp1 {levels['tp1']} tp2 {levels['tp2']} -> "
              f"R1 {geo['r1']} (p_be {geo['p_breakeven_r1']}%), R2 {geo['r2']}, "
              f"stopdist {geo['stop_dist']}, size cap {geo['size_by_cap']} / risk {geo['size_by_risk']}")

print("\n=== SPY REGIME ===")
spy = context["SPY"]
print(f"SPY close {spy['price']} chg {spy['chg%']:+.2f}% RSIw {spy['wilder_rsi14']} "
      f"ATR {spy['atr14']} SMA20 {spy['sma20']} SMA50 {spy['sma50']}")
print(f"  vs stale gate 732.71: {(spy['price']/732.71-1)*100:+.2f}%")
print(f"  vs SMA20 {spy['sma20']}: {(spy['price']/spy['sma20']-1)*100:+.2f}%; "
      f"vs SMA50 {spy['sma50']}: {(spy['price']/spy['sma50']-1)*100:+.2f}%")

print("\n=== INTRADAY / PRE-MARKET CHECK OF 5 BYTE-IDENTICAL NAMES ===")
print("Names whose report rows equal the 04 Dec report byte-for-byte:")
for ticker in ["GOOG", "GDDY", "MRVL", "MKSI", "ACMR", "CRWV"]:
    data = context[ticker]
    print(f"  {ticker}: last bar {data['last_ts']} close {data['price']} chg {data['chg%']:+.2f}%")
