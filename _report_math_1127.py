#!/usr/bin/env python3
"""Report math: trigger distances, WTM R-multiples, sizing limits, ZS claim value."""

EQUITY = 7326.71
RISK_UNIT = EQUITY * 0.01
NOTIONAL_CAP = EQUITY * 0.04

TRIGGERS = {
    "GOOG": 285.53, "RDDT": 100.95, "BCC": 70.84, "FBK": 53.85, "MRVL": 166.60,
    "GEV": 768.99, "MKSI": 215.75, "ACMR": 45.22, "AMKR": 35.99, "CRWV": 51.50,
    "WTM": 2254.41, "ITRN": 49.77, "NVDA": 165.05, "AMZN": 246.82,
}
PRICES = {
    "GOOG": 270.98, "RDDT": 91.51, "BCC": 67.63, "FBK": 52.52, "MRVL": 130.93,
    "GEV": 715.00, "MKSI": 183.82, "ACMR": 40.28, "AMKR": 32.02, "CRWV": 42.57,
    "WTM": 2213.07, "ITRN": 43.70, "NVDA": 149.30, "AMZN": 244.43,
}

print("== trigger distance (trigger/price - 1) ==")
for ticker in sorted(TRIGGERS):
    print(f"{ticker:5s} price {PRICES[ticker]:>9.2f} trigger {TRIGGERS[ticker]:>9.2f} "
          f"dist {TRIGGERS[ticker] / PRICES[ticker] - 1:+.2%}")

print("\n== GDDY LPS zone distance ==")
for level in (102.20, 103.10):
    print(f"zone {level}: price is {105.14 / level - 1:+.2%} above")

print("\n== WTM plan ==")
entry, structure_stop, generic_stop = 2254.41, 2156.00, 2104.65
risk_struct = entry - structure_stop
risk_generic = entry - generic_stop
tp1, tp2 = 2378.94, 2406.49
print(f"R(structure stop 2156) = {risk_struct:.2f} = {risk_struct / entry:.2%} of price")
print(f"R(generic stop 2104.65) = {risk_generic:.2f} = {risk_generic / entry:.2%}")
print(f"TP1 {tp1}: {tp1 - entry:.2f} = {(tp1 - entry) / risk_struct:.2f}R (struct) / "
      f"{(tp1 - entry) / risk_generic:.2f}R (generic)")
print(f"TP2 {tp2}: {tp2 - entry:.2f} = {(tp2 - entry) / risk_struct:.2f}R (struct) / "
      f"{(tp2 - entry) / risk_generic:.2f}R (generic)")
print(f"breakeven WR at TP1 = {1 / (1 + (tp1 - entry) / risk_struct):.1%}")
print(f"1 share notional {PRICES['WTM']:.2f} = {PRICES['WTM'] / EQUITY:.2%} of equity, "
      f"{PRICES['WTM'] / NOTIONAL_CAP:.2f}x the 4% cap")
print(f"1 share risk at 2156 = {risk_struct:.2f} = {risk_struct / EQUITY:.2%} of equity")
print(f"cap allows {NOTIONAL_CAP / PRICES['WTM']:.3f} shares -> whole shares = "
      f"{int(NOTIONAL_CAP // PRICES['WTM'])}")
print(f"equity needed for 1 share under 4% cap = {PRICES['WTM'] / 0.04:,.2f}")
print(f"risk unit {RISK_UNIT:.2f}, notional cap {NOTIONAL_CAP:.2f}")

print("\n== ZS claim ==")
claim = 1.135 * 209.30
print(f"claim value {claim:.2f} vs ZS 230.86 -> {claim / 230.86 - 1:+.2%}")
