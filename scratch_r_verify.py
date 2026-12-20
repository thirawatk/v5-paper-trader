"""Verify every R-multiple the panel proposed, from approved levels only.

Rule (skill 2.3): R = (TP - entry) / (entry - stop). A stop above price is VOID.
Any R1 < 1.0 is structurally unprofitable - print p_breakeven next to it.
"""
PROPOSALS = [
    # label, entry, stop, tp1, tp2
    ("Monitor: close entry / mon stop / mon TP", 259.43, 236.95, 275.34, None),
    ("Monitor: top of dip band", 257.78, 236.95, 275.34, None),
    ("Prior panel 08 Dec: SMA50 entry / 247.56 / 266.90", 255.91, 247.56, 266.90, 275.34),
    ("Exp2 breakout: buy-stop 261.70 / 255.66 / 266.80", 261.70, 255.66, 266.80, None),
    ("Exp2 pullback variant: 258.80 / 255.66 / 266.80", 258.80, 255.66, 266.80, None),
    ("Exp1 re-arm: 255.91 / 247.56 / 266.90", 255.91, 247.56, 266.90, None),
    ("Exp2 wider stop alt: 261.70 / 254.15 / 266.80", 261.70, 254.15, 266.80, None),
]

RISK_UNIT = 73.27
SINGLE_NAME_CAP = 293.07


def evaluate(label, entry, stop, tp1, tp2):
    if stop >= entry:
        print(f"{label}: VOID - stop {stop} is at/above entry {entry}")
        return
    risk = entry - stop
    r1 = (tp1 - entry) / risk
    print(f"{label}")
    print(f"   entry {entry:.2f} stop {stop:.2f} risk {risk:.2f} "
          f"tp1 {tp1:.2f} -> R1 {r1:.2f}  p_be {1 / (1 + r1) * 100:.1f}%"
          + ("" if r1 >= 1.0 else "   <<< UNPROFITABLE (R1<1.0)"))
    if tp2:
        r2 = (tp2 - entry) / risk
        print(f"   tp2 {tp2:.2f} -> R2 {r2:.2f}")
    shares_by_risk = int(RISK_UNIT // risk)
    shares_by_cap = int(SINGLE_NAME_CAP // entry)
    print(f"   size: risk-bound {shares_by_risk} sh, cap-bound {shares_by_cap} sh "
          f"-> take {min(shares_by_risk, shares_by_cap)} sh")


if __name__ == "__main__":
    for proposal in PROPOSALS:
        evaluate(*proposal)
