"""Book marks and decision arithmetic for the 22:30 FAST alert."""

CASH = 1922.00
POSITIONS = (
    ("ZS", 15, 150.00, 187.96),
    ("AMZN", 10, 259.55, 269.76),
)


def report_positions() -> float:
    equity = CASH
    for ticker, shares, cost, last in POSITIONS:
        value = shares * last
        equity += value
        pnl = (last - cost) * shares
        print(f"{ticker}: value={value:,.2f} pnl={pnl:+,.2f} pct={(last / cost - 1) * 100:+.2f}%")
    print(f"securities={sum(s * p for _, s, _, p in POSITIONS):,.2f} cash={CASH:,.2f} equity={equity:,.2f}")
    return equity


def report_zs_fills() -> None:
    for fill in (188.00, 188.80, 194.50):
        print(f"ZS fill {fill:.2f}: 10sh banks +{(fill - 150.0) * 10:,.2f} | 15sh banks +{(fill - 150.0) * 15:,.2f}")


def report_gaps(equity: float) -> None:
    print(f"ZS trim gap to 194.50: {(194.50 / 187.96 - 1) * 100:+.2f}%")
    print(f"ZS stop 188.80 breached by {187.96 - 188.80:+.2f}")
    print(f"AMZN gap to 271.50: {(271.50 / 269.76 - 1) * 100:+.2f}%")
    amzn_risk = (269.76 - 258.19) * 10
    print(f"AMZN stop risk {amzn_risk:,.2f} = {amzn_risk / equity * 100:.2f}% equity")
    print(f"ZS weight {15 * 187.96 / equity * 100:.1f}% | AMZN weight {10 * 269.76 / equity * 100:.1f}%")
    print(f"cash after 10 ZS @188: {CASH + 1880:,.2f} ({(CASH + 1880) / equity * 100:.1f}%)")
    for label, price, level in (
        ("CRWV", 55.51, 57.60),
        ("FBK", 54.72, 55.71),
        ("AMKR", 36.52, 38.62),
        ("GDDY", 113.49, 111.88),
        ("ITRN", 49.03, 51.51),
        ("ACMR", 49.34, 49.36),
        ("GOOG", 292.24, 302.95),
        ("RDDT", 99.72, 121.42),
        ("WTM", 2261.67, 2248.02),
        ("GEV", 820.22, 861.31),
    ):
        print(f"{label}: {price} vs {level} = {(level / price - 1) * 100:+.2f}%")


if __name__ == "__main__":
    book_equity = report_positions()
    report_zs_fills()
    report_gaps(book_equity)
