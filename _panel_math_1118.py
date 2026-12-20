"""Book and level arithmetic for the 2026-11-18 FULL review.

Computes current marks, both ZS fill scenarios, post-action weights and
risk, plus share counts/expectancy for each candidate setup at 1% risk.
"""
CASH = 1922.00
ZS_SHARES = 15
ZS_COST = 150.00
ZS_CLOSE = 185.19
ZS_PREV_TRIM_FILL = 190.84   # prior panel reference (17 Nov plan)
ZS_OPEN_FILL = 191.14        # actual 17 Nov open
ZS_RUNNER_STOP = 181.40      # plan stop, tagged at the 180.47 low
AMZN_SHARES = 10
AMZN_COST = 259.55
AMZN_CLOSE = 257.89
AMZN_STOP = 249.33


def money(value):
    return f"${value:,.2f}"


def pct(value, base):
    return f"{value / base * 100:.1f}%"


equity_now = CASH + ZS_SHARES * ZS_CLOSE + AMZN_SHARES * AMZN_CLOSE
risk_unit = equity_now * 0.01
print(f"Equity now: {money(equity_now)}  (ZS {money(ZS_SHARES * ZS_CLOSE)}, "
      f"AMZN {money(AMZN_SHARES * AMZN_CLOSE)}, cash {money(CASH)})")
print(f"1% risk unit: {money(risk_unit)}")
print(f"ZS weight now: {pct(ZS_SHARES * ZS_CLOSE, equity_now)} | "
      f"AMZN weight now: {pct(AMZN_SHARES * AMZN_CLOSE, equity_now)}")

print("\nZS -- exit at the plan levels (trim 10 at the 17 Nov open, runner 5 at the tagged stop)")
zs_proceeds = (10 * ZS_OPEN_FILL) + (5 * ZS_RUNNER_STOP)
zs_pnl = zs_proceeds - ZS_SHARES * ZS_COST
print(f"Proceeds {money(zs_proceeds)} | cost {money(ZS_SHARES * ZS_COST)} | "
      f"realized {money(zs_pnl)} ({zs_pnl / (ZS_SHARES * ZS_COST) * 100:+.1f}%)")
trim_pnl = 10 * (ZS_OPEN_FILL - ZS_COST)
runner_pnl = 5 * (ZS_RUNNER_STOP - ZS_COST)
print(f"  trim 10 @ {ZS_OPEN_FILL}: {money(trim_pnl)} | runner 5 @ {ZS_RUNNER_STOP}: {money(runner_pnl)}")
print(f"  alt: trim reference {ZS_PREV_TRIM_FILL} -> {money(10 * (ZS_PREV_TRIM_FILL - ZS_COST))}")
print(f"  alt: trim never filled, exit 15 @ {ZS_CLOSE}: {money(15 * (ZS_CLOSE - ZS_COST))}")

print("\nBook after: ZS flat, AMZN 5 held")
amzn_trim = 5 * AMZN_CLOSE
cash_after = CASH + zs_proceeds + amzn_trim
amzn_mark = 5 * AMZN_CLOSE
equity_after = cash_after + amzn_mark
print(f"Cash {money(cash_after)} ({pct(cash_after, equity_after)}) | "
      f"AMZN 5 sh {money(amzn_mark)} ({pct(amzn_mark, equity_after)}) | "
      f"equity {money(equity_after)}")
print(f"AMZN trim 5 @ {AMZN_CLOSE}: realized {money(5 * (AMZN_CLOSE - AMZN_COST))}")
print(f"AMZN residual risk to {AMZN_STOP}: {money(5 * (AMZN_CLOSE - AMZN_STOP))} = "
      f"{pct(5 * (AMZN_CLOSE - AMZN_STOP), equity_after)} of equity")

print("\nSizing checks at the 1% risk unit")
setups = [
    ("MKSI buy-stop 207.70 / stop 195.90 / TP1 215.65 / TP2 231.07", 207.70, 195.90, 215.65, 231.07),
    ("MKSI alt TP1 220.00", 207.70, 195.90, 220.00, 231.07),
    ("GEV close 797.77 / stop 747.00 / TP1 835.00", 797.77, 747.00, 835.00, 905.79),
    ("OPEN close 1.43 / stop 1.08 / TP1 1.65 / TP2 2.12", 1.43, 1.08, 1.65, 2.12),
    ("ZS re-entry 186.50 / stop 180.40 / TP1 203.00", 186.50, 180.40, 203.00, 210.34),
]
for label, entry, stop, tp1, tp2 in setups:
    risk_per_share = entry - stop
    shares = int(risk_unit // risk_per_share)
    print(f"{label}: risk/sh {risk_per_share:.2f} -> {shares} sh, "
          f"risk {money(shares * risk_per_share)}, notional {money(shares * entry)} = "
          f"{pct(shares * entry, equity_after)} of equity, "
          f"R1 {(tp1 - entry) / risk_per_share:.2f}, R2 {(tp2 - entry) / risk_per_share:.2f}")

print("\nGEV one-share check")
gev_risk = 2 * 55.44
print(f"2xATR stop {money(gev_risk)} = {pct(gev_risk, equity_after)} of equity; "
      f"1% budget buys {risk_unit / gev_risk:.2f} shares; 1 sh notional = "
      f"{pct(779.91, equity_after)} of equity")
print("\nSPY gate")
print(f"SPY close 732.44 vs 5 Nov crash low 732.71 -> {732.44 - 732.71:+.2f} "
      f"({(732.44 / 732.71 - 1) * 100:+.2f}%); 17 Nov low 727.00 is a new 3M low")
