"""Recompute R multiples + breakeven prob from actual entry/stop/TP. Source of truth."""
BUDGET, RISK, CAP = 2500.0, 107.0, 0.15 * 2500.0

def show(name, entry, stop, tps, note=""):
    r = entry - stop
    print(f"\n{name} entry={entry:.2f} stop={stop:.2f} risk/sh={r:.2f} ({r/entry*100:.2f}%) {note}")
    if stop >= entry:
        print("  VOID: stop at/above entry")
        return
    for label, tp in tps:
        rr = (tp - entry) / r
        p = 1 / (1 + rr) if rr > 0 else 0
        flag = "  <-- R<1.0 UNPROFITABLE" if rr < 1.0 else ""
        print(f"  {label} {tp:.2f} -> {rr:.2f}R  breakeven p={p*100:.1f}%{flag}")
    for cap_label, shares in (("risk-sized", int(RISK // r)), ("cap-sized", int(CAP // entry))):
        sh = min(shares, int(CAP // entry))
        print(f"  {cap_label}: {sh} sh  notional=${sh*entry:,.2f} ({sh*entry/CAP*100:.0f}% cap)  risk=${sh*r:.2f}")

# AFG — Wyckoff expert trigger (12-08 high 153.71 -> stop 12-08 low 152.34)
show("AFG WYCKOFF", 153.73, 152.30, [("TP1 VPOC", 158.00), ("TP2 52wH", 163.29)])
# AFG — Thorp expert compliant alt (buy-stop 156.91 over 12-04 high, stop 153.42)
show("AFG THORP-ALT", 156.91, 153.42, [("TP1 scanner", 160.35), ("TP2 52wH", 163.29)])
# RLI — Thorp expert trigger
show("RLI THORP", 66.85, 65.65, [("TP1 scanner", 70.62), ("TP2 11-27 high", 72.16)])
# RLI — Wyckoff expert trigger
show("RLI WYCKOFF", 68.45, 65.15, [("TP1 VAH", 68.25), ("TP2 52wH", 72.97)])

print("\n--- scan-suggested levels (scanner output) ---")
show("AFG SCANNER", 153.13, 147.36, [("TP2", 160.35)])
show("RLI SCANNER", 66.21, 62.68, [("TP2", 70.62)])

print("\n--- portfolio view ---")
print(f"Deploying 5sh RLI = ${5*66.85:,.2f}; risk $6.00 = {6.00/10000*100:.2f}% of a $10k book")
print("AFG+RLI correlation ~0.7-0.8 (same specialty P&C factor) -> effective bets ~1, not 2")
