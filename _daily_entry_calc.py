"""Compute buy-stop levels, R-multiples and 1%-risk sizing for today's entry candidates."""
import math

BUDGET = 2500.0
RISK_PCT = 0.01
RISK_USD = BUDGET * RISK_PCT

plans = {
    # ticker: entry, stop, tp1, tp2
    "CNXN": {"entry": 87.40, "stop": 83.30, "tp1": 93.46, "tp2": 96.91, "px": 86.83, "atr": 3.09},
    "DT":   {"entry": 62.60, "stop": 57.10, "tp1": 63.45, "tp2": 66.30, "px": 57.69, "atr": 2.43},
    "FBK":  {"entry": 54.05, "stop": 53.20, "tp1": 55.08, "tp2": 55.63, "px": 53.57, "atr": 1.18},
}

print(f"{'Ticker':<7}{'Entry':>8}{'Stop':>8}{'Risk':>7}{'Risk%':>7}{'TP1':>8}{'TP1 R':>7}{'TP2':>8}{'TP2 R':>7}{'Sh':>4}{'Notional':>10}{'%Bud':>6}")
for t, p in plans.items():
    risk = p["entry"] - p["stop"]
    r1 = (p["tp1"] - p["entry"]) / risk
    r2 = (p["tp2"] - p["entry"]) / risk
    sh = math.floor(RISK_USD / risk)
    notional = sh * p["entry"]
    print(f"{t:<7}{p['entry']:>8.2f}{p['stop']:>8.2f}{risk:>7.2f}{risk/p['entry']*100:>6.1f}%"
          f"{p['tp1']:>8.2f}{r1:>7.2f}{p['tp2']:>8.2f}{r2:>7.2f}{sh:>4}{notional:>10.2f}{notional/BUDGET*100:>5.1f}%")

print()
# ZS runner
zs_entry, zs_qty, zs_px, zs_atr, zs_trail = 150.0, 15, 237.83, 13.63, 210.57
print(f"ZS  open P&L ${(zs_px-zs_entry)*zs_qty:,.2f} ({(zs_px/zs_entry-1)*100:.2f}%) | "
      f"gain={(zs_px-zs_entry)/zs_atr:.2f} ATR | trail={zs_trail:.2f} | "
      f"locked P&L if trail hit ${(zs_trail-zs_entry)*zs_qty:,.2f} ({(zs_trail/zs_entry-1)*100:.1f}%) | "
      f"give-back ${(zs_px-zs_trail)*zs_qty:,.2f}")

# AMZN breached stop
am_entry, am_qty, am_px, am_stop, am_inval = 259.55, 10, 240.35, 249.33, 256.68
one_r = (am_entry - am_stop) * am_qty
print(f"AMZN P&L ${(am_px-am_entry)*am_qty:,.2f} ({(am_px/am_entry-1)*100:.2f}%) | 1R=${one_r:.2f} | "
      f"loss={((am_px-am_entry)*am_qty)/one_r:.2f}R | stop exceeded by ${am_stop-am_px:.2f}/sh "
      f"(${(am_stop-am_px)*am_qty:,.2f}) | invalidation exceeded by ${am_inval-am_px:.2f}")

# Slack to stop if held at Monday open
print(f"AMZN extra downside risk per $1 drop: ${am_qty:.0f}")
