#!/usr/bin/env python3
"""Verify the book and risk arithmetic quoted in tonight's expert review."""

CASH = 1922.00
ZS_SHARES, ZS_COST, ZS_PRICE, ZS_STOP = 15, 150.00, 192.47, 183.80
AMZN_SHARES, AMZN_COST, AMZN_PRICE, AMZN_STOP = 10, 259.55, 266.66, 258.19
EQUITY = ZS_SHARES * ZS_PRICE + AMZN_SHARES * AMZN_PRICE + CASH
RISK_UNIT = EQUITY * 0.01

def pct(value):
    return 100.0 * value / EQUITY

zs_trim_pnl = 10 * (ZS_PRICE - ZS_COST)
cash_after = CASH + 10 * ZS_PRICE
runner_risk = 5 * (ZS_PRICE - ZS_STOP)
current_zs_risk = ZS_SHARES * (ZS_PRICE - ZS_STOP)
amzn_pnl = AMZN_SHARES * (AMZN_PRICE - AMZN_COST)
amzn_risk_untrimmed = AMZN_SHARES * (AMZN_PRICE - AMZN_STOP)
amzn_risk_trimmed = 6 * (AMZN_PRICE - AMZN_STOP)

print(f"equity            = ${EQUITY:,.2f}")
print(f"1% risk unit      = ${RISK_UNIT:,.2f}")
print(f"ZS value          = ${ZS_SHARES * ZS_PRICE:,.2f} ({pct(ZS_SHARES * ZS_PRICE):.1f}%)")
print(f"AMZN value        = ${AMZN_SHARES * AMZN_PRICE:,.2f} ({pct(AMZN_SHARES * AMZN_PRICE):.1f}%)")
print(f"ZS unrealized     = ${ZS_SHARES * (ZS_PRICE - ZS_COST):,.2f} ({100 * (ZS_PRICE / ZS_COST - 1):.1f}%)")
print(f"ZS trim-10 P&L    = ${zs_trim_pnl:,.2f}")
print(f"cash after trim   = ${cash_after:,.2f}")
print(f"ZS 5sh value      = ${5 * ZS_PRICE:,.2f} ({pct(5 * ZS_PRICE):.1f}%)")
print(f"ZS 5sh risk       = ${runner_risk:,.2f} ({pct(runner_risk):.2f}%)")
print(f"ZS 15sh risk      = ${current_zs_risk:,.2f} ({pct(current_zs_risk):.2f}%)")
print(f"AMZN unrealized   = ${amzn_pnl:,.2f} ({100 * (AMZN_PRICE / AMZN_COST - 1):.1f}%)")
print(f"AMZN 10sh risk    = ${amzn_risk_untrimmed:,.2f} ({pct(amzn_risk_untrimmed):.2f}%)")
print(f"AMZN 6sh risk     = ${amzn_risk_trimmed:,.2f} ({pct(amzn_risk_trimmed):.2f}%)")
print(f"cash+all trims    = ${cash_after + 4 * AMZN_PRICE:,.2f}")
