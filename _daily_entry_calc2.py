"""BCC post-trigger sizing + R multiples (trigger printed Oct 30; not executed)."""
import math
BUDGET, RISK_USD = 2500.0, 25.0

bcc_entry_plan = 78.65
bcc_px = 78.83
bcc_stop = 74.30
bcc_atr = 2.27
for label, entry in (("plan-fill 78.65", bcc_entry_plan), ("mon-open 78.83", bcc_px)):
    risk = entry - bcc_stop
    tp1, tp2 = 85.20, 88.40
    sh = math.floor(RISK_USD / risk)
    print(f"BCC {label:<16} risk={risk:.2f} ({risk/entry*100:.1f}%) "
          f"TP1={tp1:.2f} {(tp1-entry)/risk:.2f}R  TP2={tp2:.2f} {(tp2-entry)/risk:.2f}R  "
          f"sh={sh} notional=${sh*entry:,.2f} ({sh*entry/BUDGET*100:.0f}% budget)")
print(f"BCC ATR stop would be {bcc_px-2*bcc_atr:.2f} vs structural 74.30")
print(f"BCC gap from trigger: {(bcc_px/bcc_entry_plan-1)*100:+.2f}%")
print()
# CNXN sanity: distance from trigger
print(f"CNXN trigger 87.40 is {(87.40/86.83-1)*100:+.2f}% above close -> not printed")
# DT hypothetical EV at 60% WR
for w in (0.5, 0.6):
    print(f"DT EV @ {w:.0%} WR, 0.15R TP1: {w*0.15-(1-w)*1:+.2f}R")
