"""Verify panel risk arithmetic for the 04 Nov 2026 entry-monitor review."""

EQUITY = 15 * 225.09 + 10 * 250.69 + 1922.0
RISK_UNIT = EQUITY * 0.01


def show(label: str, value: float, unit: str = "$") -> None:
    print(f"{label:<46} {unit}{value:,.2f}")


show("Equity", EQUITY)
show("1% risk unit", RISK_UNIT)

print("\nZS  spot 225.09 / entry 150.00")
for shares in (3, 4, 5):
    risk = shares * (225.09 - 202.90)
    show(f"ZS keep {shares} @ stop 202.90 risk", risk)
    show(f"  ... as % of equity", risk / EQUITY * 100, "%")
show("ZS keep 5 @ stop 210.57 risk", 5 * (225.09 - 210.57))
show("  ... as % of equity", 5 * (225.09 - 210.57) / EQUITY * 100, "%")
show("ZS sell 12 proceeds", 12 * 225.09)
show("ZS sell 12 realised P&L", 12 * (225.09 - 150.00))
show("ZS 3-share weight after trim", 3 * 225.09 / EQUITY * 100, "%")

print("\nAMZN  spot 250.69 / entry 259.55")
for shares in (10, 7, 3):
    show(f"AMZN {shares} sh P&L at spot", shares * (250.69 - 259.55))
for level in (250.69, 244.50, 242.85, 229.36, 256.68):
    show(f"AMZN 10 sh at {level}", 10 * (level - 259.55))
show("AMZN 3 sh risk to 244.50", 3 * (250.69 - 244.50))
show("  ... as % of equity", 3 * (250.69 - 244.50) / EQUITY * 100, "%")
show("AMZN R:R to POC 252.47", (252.47 - 250.69) / (250.69 - 229.36), "x ")
show("AMZN R:R to SMA50 253.79", (253.79 - 250.69) / (250.69 - 229.36), "x ")

print("\nGEV  spot 918.20 / 03 Nov low 882.00")
for target, name in ((932.64, "SMA50"), (942.34, "POC"), (984.20, "SMA100")):
    show(f"Chase R:R to {name}", (target - 918.20) / (918.20 - 882.00), "x ")
for entry, stop, name in ((899.50, 881.90, "retest 899.50"), (934.70, 910.00, "reclaim 934.70")):
    risk_per_share = entry - stop
    show(f"{name} risk/share", risk_per_share)
    show(f"{name} R to POC", (942.34 - entry) / risk_per_share, "x ")
    show(f"{name} R to SMA100", (984.20 - entry) / risk_per_share, "x ")
    show(f"{name} 1 sh risk", risk_per_share)
    show(f"{name} 2 sh risk (% equity)", 2 * risk_per_share / EQUITY * 100, "%")

show("\nCash after ZS12 + AMZN7 trims", 1922 + 12 * 225.09 + 7 * 250.69)
