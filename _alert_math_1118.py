"""Verify the FAST-mode book arithmetic: ZS realized, AMZN trim, equity, risk units."""
ZS_ENTRY = 150.00
ZS_TRIM_PRICE = 191.14
ZS_RUNNER_PRICE = 181.40
ZS_CLOSE = 185.19
AMZN_ENTRY = 259.55
AMZN_CLOSE = 257.89
AMZN_STOP = 249.33
CASH_BEFORE = 1922.00
MKSI_ENTRY = 207.70
MKSI_STOP = 195.90
EQ_PRIOR = 7278.75


def main():
    trim_pnl = (ZS_TRIM_PRICE - ZS_ENTRY) * 10
    runner_pnl = (ZS_RUNNER_PRICE - ZS_ENTRY) * 5
    zs_total = trim_pnl + runner_pnl
    cash_after_zs = CASH_BEFORE + ZS_TRIM_PRICE * 10 + ZS_RUNNER_PRICE * 5
    print(f"ZS: trim 10 @ {ZS_TRIM_PRICE} = {trim_pnl:+.2f} | runner 5 @ {ZS_RUNNER_PRICE} = {runner_pnl:+.2f} "
          f"| total {zs_total:+.2f} ({zs_total / (ZS_ENTRY * 15) * 100:+.2f}%)")
    print(f"ZS fallback: all 15 at {ZS_CLOSE} = {(ZS_CLOSE - ZS_ENTRY) * 15:+.2f} "
          f"({(ZS_CLOSE / ZS_ENTRY - 1) * 100:+.2f}%)")
    print(f"cash after ZS exit: {cash_after_zs:.2f}")

    amzn_mark = AMZN_CLOSE * 10
    equity = cash_after_zs + amzn_mark
    print(f"AMZN 10 sh mark {amzn_mark:.2f} ({(AMZN_CLOSE / AMZN_ENTRY - 1) * 100:+.2f}%) | equity {equity:.2f}")
    print(f"AMZN weight {amzn_mark / equity * 100:.1f}% | ZS weight before exit {ZS_CLOSE * 15 / EQ_PRIOR * 100:.1f}%")

    trim_pnl_amzn = (AMZN_CLOSE - AMZN_ENTRY) * 5
    cash_after_trim = cash_after_zs + AMZN_CLOSE * 5
    residual = AMZN_CLOSE * 5
    equity_after = cash_after_trim + residual
    risk = (AMZN_CLOSE - AMZN_STOP) * 5
    print(f"AMZN trim 5 @ {AMZN_CLOSE} = {trim_pnl_amzn:+.2f} | cash {cash_after_trim:.2f} "
          f"({cash_after_trim / equity_after * 100:.1f}%) | residual {residual:.2f} "
          f"({residual / equity_after * 100:.1f}%)")
    print(f"AMZN residual risk to {AMZN_STOP}: {risk:.2f} = {risk / equity_after * 100:.2f}% of equity")

    mksi_risk = MKSI_ENTRY - MKSI_STOP
    print(f"MKSI: risk/sh {mksi_risk:.2f} | 6 sh = {mksi_risk * 6:.2f} ({mksi_risk * 6 / equity_after * 100:.2f}%) "
          f"| notional {MKSI_ENTRY * 6:.2f} ({MKSI_ENTRY * 6 / equity_after * 100:.1f}%)")

    print(f"ZS re-entry trigger 186.50 is {(186.50 / ZS_CLOSE - 1) * 100:+.2f}% from spot")
    print(f"MKSI buy-stop 207.70 is {(MKSI_ENTRY / 206.44 - 1) * 100:+.2f}% from spot")
    print(f"SPY 732.44 vs gate 732.71 = {(732.44 / 732.71 - 1) * 100:+.3f}% -> gate CLOSED")
    print(f"WTM 1 sh {2230.54:.2f} = {2230.54 / equity_after * 100:.1f}% of equity")
    print(f"GEV 1 sh {779.91:.2f} = {779.91 / equity_after * 100:.1f}% of equity; 2xATR risk "
          f"{55.44 * 2:.2f} = {55.44 * 2 / equity_after * 100:.2f}%")
    print(f"OPEN 207 sh = {207 * 1.18:.2f} = {207 * 1.18 / equity_after * 100:.1f}% of equity")
    print(f"GDDY spot vs spring floor 112.03: {(106.71 / 112.03 - 1) * 100:+.2f}%")


if __name__ == "__main__":
    main()
