"""Re-price GDDY/AMZN/ZS against the panel's structural stops (31 Dec 2026).

Compares the carried candidate stops with the candle-low structure stops the
Wyckoff expert proposed, printing R1, breakeven probability and stop width in
ATR for each, plus the gate-gap in ATR.
"""
import json

CASH = 7326.71
RISK_UNIT = CASH * 0.01
CAP = CASH * 0.04
ATR = {"GDDY": 3.64, "AMZN": 6.49, "ZS": 14.12}

CANDIDATES = [
    # ticker, gate, stop, tp1, label
    ("GDDY", 106.78, 101.10, 114.00, "candidate (carried)"),
    ("GDDY", 106.78, 103.85, 114.00, "structural shelf top (31 Dec low)"),
    ("GDDY", 106.80, 103.85, 114.00, "structural, 2c above gate"),
    ("AMZN", 275.60, 266.50, 285.00, "candidate (carried)"),
    ("AMZN", 275.60, 267.90, 285.00, "structural (30 Dec low)"),
    ("ZS", 313.64, 300.90, None, "structural shelf (BUEC trigger)"),
]

for ticker, gate, stop, tp1, label in CANDIDATES:
    risk = gate - stop
    row = {
        "ticker": ticker,
        "label": label,
        "gate": gate,
        "stop": stop,
        "stop_atr": round(risk / ATR[ticker], 2),
        "r1": None if tp1 is None else round((tp1 - gate) / risk, 2),
        "p_be": None if tp1 is None else round(100.0 / (1.0 + (tp1 - gate) / risk), 1),
        "shares_cap": int(CAP // gate),
    }
    if tp1:
        row["risk_dollars_cap"] = round((CAP // gate) * risk, 2)
        row["risk_pct_book"] = round((CAP // gate) * risk / CASH * 100, 2)
    print(json.dumps(row))

print(f"\nrisk unit ${RISK_UNIT:.2f} | 4% cap ${CAP:.2f}")
