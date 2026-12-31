"""Geometry + arithmetic checks for the 31 Dec 2026 3-expert panel.

For each armed setup it prints R1/R2, breakeven probability, stop width in ATR,
gap-to-gate in ATR, and position size under the 1% risk unit / 4% single-name cap.
"""
import json

CASH = 7326.71
RISK_FRACTION = 0.01
SINGLE_NAME_CAP_FRACTION = 0.04
RISK_UNIT = CASH * RISK_FRACTION
CAP = CASH * SINGLE_NAME_CAP_FRACTION

SETUPS = {
    "GDDY": {"spot": 105.48, "atr": 3.64, "gate": 106.78, "stop": 101.10, "tp1": 114.00, "tp2": 118.00},
    "AMZN": {"spot": 271.84, "atr": 6.49, "gate": 275.60, "stop": 266.50, "tp1": 285.00, "tp2": 290.00},
    "ZS": {"spot": 304.39, "atr": 14.12, "gate": 300.00, "stop": None, "tp1": None, "tp2": None},
    "CRWV": {"spot": 53.82, "atr": 4.80, "gate": 58.08, "stop": 53.20, "tp1": 62.00, "tp2": 66.00},
    "GEV": {"spot": 807.05, "atr": 34.65, "gate": 869.93, "stop": 788.27, "tp1": 1052.78, "tp2": None},
}


def geometry(name, setup):
    gate, stop, tp1, tp2 = setup["gate"], setup["stop"], setup["tp1"], setup["tp2"]
    out = {
        "ticker": name,
        "spot": setup["spot"],
        "gate": gate,
        "gap_to_gate_atr": None if gate is None else round(abs(gate - setup["spot"]) / setup["atr"], 2),
    }
    if gate and stop and tp1:
        risk = gate - stop
        out["r1"] = round((tp1 - gate) / risk, 2)
        out["p_be"] = round(100.0 / (1.0 + out["r1"]), 1)
        out["r2"] = None if not tp2 else round((tp2 - gate) / risk, 2)
        out["stop_atr"] = round(risk / setup["atr"], 2)
        shares = int(CAP // gate)
        out["shares"] = shares
        out["notional"] = round(shares * gate, 2)
        out["risk_dollars"] = round(shares * risk, 2)
        out["risk_pct_book"] = round(shares * risk / CASH * 100, 2)
        out["full_risk_unit_shares"] = round(RISK_UNIT / risk, 1)
    return out


print(f"risk unit ${RISK_UNIT:.2f} | 4% cap ${CAP:.2f} | cash ${CASH:.2f}")
for name, setup in SETUPS.items():
    print(json.dumps(geometry(name, setup)))

# ZS: the monitor upgrade case — 300 close reclaimed, but closeLoc 23.6% and vol 0.91x
print("\nZS context: prior upthrust 293.87 confirmed 30 Dec; 31 Dec close 304.39 (+3.64%) on 0.91x vol")
print("ZS close_loc 23.6% -> gave back most of the day's range; hi20 309.58 untouched")
