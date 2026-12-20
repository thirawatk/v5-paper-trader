"""Verify book arithmetic and required report structure for the 17 Nov expert review."""
from pathlib import Path

REPORT = Path('/root/.hermes/profiles/trader/scripts/entry_monitor_expert_review.md')

ZS_ENTRY, ZS_QTY, ZS_PRICE = 150.00, 15, 190.84
AMZN_ENTRY, AMZN_QTY, AMZN_PRICE = 259.55, 10, 257.75
CASH = 1922.00
ZS_STOP, AMZN_STOP = 181.40, 249.33

equity = ZS_QTY * ZS_PRICE + AMZN_QTY * AMZN_PRICE + CASH
print(f"equity {equity:,.2f}")
print(f"ZS value {ZS_QTY * ZS_PRICE:,.2f} = {ZS_QTY * ZS_PRICE / equity * 100:.1f}%")
print(f"AMZN value {AMZN_QTY * AMZN_PRICE:,.2f} = {AMZN_QTY * AMZN_PRICE / equity * 100:.1f}%")
print(f"cash weight {CASH / equity * 100:.1f}%")
print(f"1% risk {equity * 0.01:,.2f}")

zs_sale = 10 * ZS_PRICE
amzn_sale = 5 * AMZN_PRICE
print(f"ZS sell10 {zs_sale:,.2f} realized {10 * (ZS_PRICE - ZS_ENTRY):+,.2f}")
print(f"AMZN sell5 {amzn_sale:,.2f} realized {5 * (AMZN_PRICE - AMZN_ENTRY):+,.2f}")
print(f"cash after {CASH + zs_sale + amzn_sale:,.2f} = {(CASH + zs_sale + amzn_sale) / equity * 100:.1f}%")
print(f"ZS 5sh {5 * ZS_PRICE:,.2f} = {5 * ZS_PRICE / equity * 100:.1f}%")
print(f"AMZN 5sh {5 * AMZN_PRICE:,.2f} = {5 * AMZN_PRICE / equity * 100:.1f}%")

zs_risk = 5 * (ZS_PRICE - ZS_STOP)
amzn_risk = 5 * (AMZN_PRICE - AMZN_STOP)
print(f"ZS risk {zs_risk:,.2f} = {zs_risk / equity * 100:.2f}%")
print(f"AMZN risk {amzn_risk:,.2f} = {amzn_risk / equity * 100:.2f}%")
print(f"total risk {zs_risk + amzn_risk:,.2f} = {(zs_risk + amzn_risk) / equity * 100:.2f}%")
print(f"risk before {15 * (ZS_PRICE - ZS_STOP) + 10 * (AMZN_PRICE - AMZN_STOP):,.2f} = "
      f"{(15 * (ZS_PRICE - ZS_STOP) + 10 * (AMZN_PRICE - AMZN_STOP)) / equity * 100:.2f}%")

first_line = REPORT.read_text().splitlines()[0]
print("first line:", first_line)
print("has verdict table:", "| Ticker | Verdict | Action | Entry | Stop | TP1 | TP2 | Size |" in REPORT.read_text())
print("spy gap to crash low:", f"{(739.95 - 732.71) / 739.95 * 100:.2f}%")
print("WTM weight:", f"{2259.23 / equity * 100:.1f}%")
