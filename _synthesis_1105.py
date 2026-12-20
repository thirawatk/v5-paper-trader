"""Synthesis arithmetic for the 05 Nov 2026 entry-monitor expert review (v2: mark-to-market equity)."""

CASH = 1922.00
ZS_ENTRY, ZS_SHARES, ZS_PRICE = 150.00, 15, 224.44
AMZN_ENTRY, AMZN_SHARES, AMZN_PRICE = 259.55, 10, 266.03
EQUITY = ZS_SHARES * ZS_PRICE + AMZN_SHARES * AMZN_PRICE + CASH
RISK = EQUITY * 0.01


def share(size, entry, stop, risk):
    distance = entry - stop
    count = int(risk // distance)
    print(
        f"{size}: {count} sh | notional ${count * entry:,.2f} ({100 * count * entry / EQUITY:.1f}% equity) "
        f"| risk ${count * distance:,.2f} ({100 * count * distance / EQUITY:.2f}%)"
    )


def main():
    print(f"Equity at market ${EQUITY:,.2f} | 1% = ${RISK:,.2f}\n")

    trim, runner, stop = 10, 5, 207.14
    banked = trim * (ZS_PRICE - ZS_ENTRY)
    floor = runner * (stop - ZS_ENTRY)
    print(f"ZS sell {trim} @ {ZS_PRICE}: +${banked:,.2f}")
    print(f"ZS runner {runner} @ stop {stop}: +${floor:,.2f}; total floor +${banked + floor:,.2f}")
    print(f"  runner risk from close ${runner * (ZS_PRICE - stop):,.2f} = {100 * runner * (ZS_PRICE - stop) / EQUITY:.2f}% equity")
    print(f"  all-out now +${ZS_SHARES * (ZS_PRICE - ZS_ENTRY):,.2f}")
    for target in (232.01, 242.83, 260.45):
        print(f"  runner at {target}: total +${banked + runner * (target - ZS_ENTRY):,.2f}")
    peak = ZS_SHARES * (260.45 - ZS_ENTRY)
    print(f"  floor as % of peak ${peak:,.2f}: {100 * (banked + floor) / peak:.1f}%")
    print(f"  ZS weight {100 * ZS_SHARES * ZS_PRICE / EQUITY:.1f}% -> {100 * runner * ZS_PRICE / EQUITY:.1f}%")
    print(f"  cash after trim ${CASH + trim * ZS_PRICE:,.2f} ({100 * (CASH + trim * ZS_PRICE) / EQUITY:.1f}%)\n")

    share("MKSI re-anchor", 213.41, 189.90, RISK)
    share("FBK BUEC risk-based", 54.90, 53.68, RISK)
    print(f"FBK 30-sh cap: notional ${30 * 54.90:,.2f} ({100 * 30 * 54.90 / EQUITY:.1f}%), risk ${30 * 1.22:,.2f}\n")
    share("OPEN 0.5%", 2.08, 1.85, RISK * 0.5)
    print(f"OPEN 170 sh: notional ${170 * 2.08:,.2f}, risk ${170 * 0.23:,.2f}\n")

    print(f"AMZN unrealized: +${AMZN_SHARES * (AMZN_PRICE - AMZN_ENTRY):,.2f} ({100 * (AMZN_PRICE - AMZN_ENTRY) / AMZN_ENTRY:.2f}%)")
    print(f"  TP1 274.88 = {(274.88 - AMZN_ENTRY) / 10.22:.2f}R (1R = 2xATR $10.22) | invalidation 256.68 = {(256.68 - AMZN_ENTRY) / 10.22:+.2f}R")
    print(f"  TP1 distance from close {100 * (274.88 - AMZN_PRICE) / AMZN_PRICE:.2f}%")


if __name__ == "__main__":
    main()
