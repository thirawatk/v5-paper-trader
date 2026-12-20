#!/usr/bin/env python3
"""Position-sizing and R-multiple arithmetic for the 24 Nov 2026 FULL-mode review.

Prints only numbers the report cites, so every figure in the recap is computed
rather than estimated. Read-only.
"""
EQUITY = 7326.71
RISK_PCT = 0.01
CAP_PCT = 0.04
SPY_CLOSE = 722.29
SPY_GATE = 732.71

WATCH_DISTANCES = [
    ("GOOG", 279.53, 285.53),
    ("RDDT", 88.76, 100.95),
    ("GDDY", 101.78, 110.45),
    ("NVDU", 66.32, 88.22),
    ("BCC", 65.41, 70.84),
    ("FBK", 52.15, 53.85),
    ("MRVL", 144.74, 166.60),
    ("OPEN", 1.27, 1.52),
    ("ACMR", 45.17, 46.44),
    ("AMKR", 34.81, 35.99),
    ("CRWV", 48.33, 51.50),
    ("ITRN", 46.58, 49.77),
    ("ZS", 229.24, 213.17),
    ("WTM", 2208.39, 2254.26),
]

PLANS = [
    ("AMZN monitor", 255.07, 237.19, 257.74, 275.34, 1),
    ("AMZN synth  ", 258.60, 250.40, 267.74, 275.34, 1),
    ("AMZN wyckoff", 262.53, 250.62, 267.74, 275.34, 6),
    ("NVDA synth  ", 166.30, 155.90, 178.91, 206.08, 1),
    ("NVDA stopA  ", 165.05, 156.93, 178.91, 206.08, 1),
    ("GEV planA   ", 770.50, 748.98, 813.05, 872.25, 0.37),
    ("MKSI short  ", 202.31, 216.05, 184.52, 173.13, 5),
]


def print_plan(label, entry, stop, tp1, tp2, shares):
    risk_per_share = entry - stop
    notional = entry * shares
    cash_risk = risk_per_share * shares
    reward_tp1 = tp1 - entry
    breakeven = risk_per_share / (risk_per_share + reward_tp1) * 100
    print(
        f"{label} entry {entry:.2f} stop {stop:.2f} risk/sh {risk_per_share:.2f} | "
        f"TP1 {tp1:.2f} {(reward_tp1 / risk_per_share):.2f}R | "
        f"TP2 {tp2:.2f} {(tp2 - entry) / risk_per_share:.2f}R | "
        f"{shares} sh notional {notional:.2f} ({notional / EQUITY * 100:.2f}% eq) | "
        f"cash risk {cash_risk:.2f} ({cash_risk / EQUITY * 100:.3f}% eq) | "
        f"BE-WR(TP1) {breakeven:.1f}%"
    )


def main():
    print(
        f"equity {EQUITY:,.2f} | risk 1% {EQUITY * RISK_PCT:.2f} | "
        f"cap 4% {EQUITY * CAP_PCT:.2f}"
    )
    print(
        f"gate SPY {SPY_CLOSE:.2f} vs {SPY_GATE:.2f} = "
        f"{(SPY_CLOSE / SPY_GATE - 1) * 100:+.2f}%"
    )
    print()
    for plan in PLANS:
        print_plan(*plan)
    print()
    for ticker, price, sma20 in WATCH_DISTANCES:
        print(f"{ticker}: {price:.2f} vs SMA20 {sma20:.2f} = {(price / sma20 - 1) * 100:+.2f}%")


if __name__ == "__main__":
    main()
