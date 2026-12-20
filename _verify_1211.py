#!/usr/bin/env python3
"""Verify the panel's structural claims and candidate plans against real bars.

Checks: (1) ACMR spring validity, (2) CRWV shelf lows, (3) OPEN ceiling stepdown,
(4) R multiples for the panel-proposed plans, (5) stop distance in ATR units.
"""
import json

ATR = {"OPEN": 0.1438, "ACMR": 3.7053, "CRWV": 5.3693, "SPY": 13.2237}
PRICE = {"OPEN": 1.035, "ACMR": 37.81, "CRWV": 43.93, "SPY": 703.50}


def atr_units(level, ticker):
    """Positive = level above spot, negative = level below spot, in ATRs."""
    return (level - PRICE[ticker]) / ATR[ticker]


def r_and_p(entry, stop, target):
    risk = entry - stop
    r_value = (target - entry) / risk
    return round(r_value, 2), round(100 / (1 + r_value), 1)


def report_plan(name, entry, stop, targets):
    risk = entry - stop
    rows = []
    for target in targets:
        r_value, p_be = r_and_p(entry, stop, target)
        rows.append({"target": target, "R": r_value, "p_be_pct": p_be,
                     "viable": r_value >= 1.0})
    return {
        "plan": name, "entry": entry, "stop": stop,
        "risk_per_share": round(risk, 2),
        "stop_atr_units": round(risk / ATR[name.split()[0]], 2),
        "targets": rows,
        "gap_through_stop_1atr_R": round(-(risk + ATR[name.split()[0]]) / risk, 2),
    }


print("=== 1. ACMR spring validity: did 07 Dec approach the real structure low? ===")
acmr_structure_low = 35.72
acmr_7dec_low = 38.40
print(f"25 Nov structure low ${acmr_structure_low} vs 07 Dec low ${acmr_7dec_low}: "
      f"gap ${round(acmr_7dec_low - acmr_structure_low, 2)} = "
      f"{round((acmr_7dec_low / acmr_structure_low - 1) * 100, 2)}% above -> "
      f"{'NOT a spring of the range floor' if acmr_7dec_low > acmr_structure_low * 1.01 else 'spring plausible'}")

print("\n=== 2. CRWV shelf lows: higher lows or not? ===")
crwv_lows = {"07 Dec": 44.80, "08 Dec": 44.48, "09 Dec": 44.58}
for day, low in crwv_lows.items():
    print(f"  {day}: ${low}")
print(f"  sequence 44.80 -> 44.48 -> 44.58: 44.48 < 44.80 so NOT three higher lows. "
      f"Mean ${round(sum(crwv_lows.values()) / 3, 2)}, 10 Dec close $43.93 = "
      f"{round((43.93 / (sum(crwv_lows.values()) / 3) - 1) * 100, 2)}% below mean")

print("\n=== 3. OPEN ceilings (lower highs?) ===")
open_highs = {"27 Nov": 1.36, "01 Dec": 1.26, "04 Dec": 1.25, "09 Dec": 1.19, "10 Dec": 1.16}
print("  " + " -> ".join(f"{d} ${h}" for d, h in open_highs.items()))
print(f"  Monotonic descending: {list(open_highs.values()) == sorted(open_highs.values(), reverse=True)}")

print("\n=== 4. Stop distances in ATR for the monitor's own levels ===")
for ticker, level in [("OPEN", 2.00), ("ACMR", 38.55), ("ACMR", 40.35), ("CRWV", 47.70)]:
    print(f"  {ticker} level ${level}: {round(atr_units(level, ticker), 2)} ATR vs spot ${PRICE[ticker]}")

print("\n=== 5. Panel-proposed plans (Wyckoff Expert 2) vs my pre-panel candidates ===")
plans = [
    report_plan("ACMR Expert2 reclaim", 38.70, 37.60, [41.58, 43.36]),
    report_plan("CRWV Expert2 shelflong", 44.60, 43.30, [47.70, 50.52]),
    report_plan("OPEN Expert1", 1.45, 1.30, [1.65, 1.85]),
]
for plan in plans:
    print(f"\n  {plan['plan']}: entry ${plan['entry']} stop ${plan['stop']} "
          f"risk/sh ${plan['risk_per_share']} = {plan['stop_atr_units']} ATR")
    for target in plan["targets"]:
        print(f"     TP {target['target']}: R {target['R']} (p_be {target['p_be_pct']}%) "
              f"{'OK' if target['viable'] else 'REJECT R<1'}")
    print(f"     one-ATR gap through stop = {plan['gap_through_stop_1atr_R']}R")

print("\n=== 6. Regime gate ===")
gate = 732.71
print(f"  SPY ${PRICE['SPY']} vs gate ${gate}: {round((PRICE['SPY'] / gate - 1) * 100, 2)}% "
      f"-> gate {'OPEN' if PRICE['SPY'] > gate else 'CLOSED'}")
print(f"  SPY 10 Dec move {round(-2.93 * 100 / 100, 2)}% = "
      f"{round(-2.93 / (ATR['SPY'] / PRICE['SPY'] * 100), 2)} ATR in ATR% terms")
