"""Print R multiples + breakeven probabilities for the panel's numbers (all NO BET)."""

rows = {
    "HAYW": {"entry": 15.33, "stop": 15.02, "tp1": 16.41, "tp2": 16.58, "atr": 0.5736},
    "SIGI": {"entry": 99.96, "stop": 94.55, "tp1": 102.90, "tp2": 105.48, "atr": 2.4294},
    "AMPH": {"entry": 28.55, "stop": 27.65, "tp1": 29.31, "tp2": 30.66, "atr": 1.0515},
    "IPAR": {"entry": 130.77, "stop": 125.20, "tp1": 138.00, "tp2": 141.65, "atr": 4.3434},
}
for t, r in rows.items():
    risk = r["entry"] - r["stop"]
    r1 = (r["tp1"] - r["entry"]) / risk
    r2 = (r["tp2"] - r["entry"]) / risk
    print(f"{t}: entry {r['entry']} stop {r['stop']} risk/atr {risk/r['atr']:.2f} | R1 {r1:.2f} p={1/(1+r1):.2f} | R2 {r2:.2f} p={1/(1+r2):.2f}")
