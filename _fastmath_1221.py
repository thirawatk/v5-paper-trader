#!/usr/bin/env python3
"""FAST-mode arithmetic check for the 22:30 ICT 21 Dec 2026 entry monitor fire.

Recomputes R multiples at live intraday marks against the 04:30 panel's
approved levels so the alert file reports real numbers, not estimates.
"""
from dataclasses import dataclass

RISK_UNIT = 73.27
CAP_4PCT = 293.07


@dataclass(frozen=True)
class Plan:
    """An approved panel plan: live mark, entry trigger, stop and TP1."""

    live: float
    entry: float
    stop: float
    tp1: float


PLANS = {
    "GOOG": Plan(291.33, 279.26, 271.60, 295.77),
    "AMZN": Plan(268.29, 257.78, 239.56, 275.34),
    "AMZN_retest": Plan(268.29, 255.00, 253.87, 275.34),
    "MRVL": Plan(171.86, 179.65, 158.77, 207.03),
    "FBK": Plan(43.81, 44.55, 42.54, 46.30),
    "AMKR": Plan(32.03, 33.64, 28.94, 36.85),
    "GEV": Plan(823.26, 862.28, 776.63, 1052.78),
    "MKSI": Plan(205.51, 219.60, 191.56, 216.40),
    "ACMR": Plan(39.19, 38.65, 35.72, 41.58),
    "CRWV": Plan(53.40, 52.56, 45.73, 58.72),
}


def r_multiple(entry: float, stop: float, target: float) -> float:
    """Return reward per unit of risk between entry and target."""
    return (target - entry) / (entry - stop)


def p_breakeven(r1: float) -> float:
    """Return the win rate at which a 1R risk with payoff r1 breaks even."""
    return 1.0 / (1.0 + r1)


def print_plan_table() -> None:
    print(f"{'ticker':<14}{'live':>9}{'entry':>9}{'stop':>9}{'TP1':>9}"
          f"{'R1':>8}{'p_be':>8}{'to_gate%':>10}")
    for name, p in PLANS.items():
        r1 = r_multiple(p.entry, p.stop, p.tp1)
        gap = (p.entry / p.live - 1.0) * 100.0
        print(f"{name:<14}{p.live:>9.2f}{p.entry:>9.2f}{p.stop:>9.2f}{p.tp1:>9.2f}"
              f"{r1:>8.2f}{p_breakeven(r1) * 100:>7.1f}%{gap:>9.2f}%")


def print_live_r1() -> None:
    print("\nR1 at LIVE mark (no-chase check):")
    for name, p in PLANS.items():
        if name.endswith("_retest"):
            continue
        r1 = r_multiple(p.live, p.stop, p.tp1)
        print(f"{name:<14} R1_live {r1:>6.2f}  p_be {p_breakeven(r1) * 100:>5.1f}%")


def print_sizing() -> None:
    print("\nWhole-share sizing under the 4% cap:")
    for name, p in PLANS.items():
        if name.endswith("_retest"):
            continue
        shares = int(CAP_4PCT // p.entry)
        risk = shares * (p.entry - p.stop)
        print(f"{name:<14} {shares} sh @ {p.entry:.2f} = ${shares * p.entry:.0f} "
              f"risk ${risk:.0f} = {risk / RISK_UNIT * 100:.0f}% of unit")


def main() -> None:
    print_plan_table()
    print_live_r1()
    print_sizing()


if __name__ == "__main__":
    main()
