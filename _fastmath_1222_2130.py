#!/usr/bin/env python3
"""FAST-mode arithmetic for the 21:30 ICT 22 Dec 2026 intraday fire.

Recomputes distance-to-gate, R1 and kill-level buffers at the live intraday
marks against the 04:30 panel's approved levels, so the alert file reports
measured numbers rather than estimates.
"""
from dataclasses import dataclass

RISK_UNIT = 73.27
CAP_4PCT = 293.07


@dataclass(frozen=True)
class Plan:
    """Panel-approved plan: live mark, entry gate, stop and TP1."""

    live: float
    gate: float
    stop: float
    tp1: float
    kill: float


PLANS = {
    "AMZN": Plan(271.21, 270.20, 253.87, 275.34, 256.28),
    "FBK": Plan(44.20, 44.55, 42.54, 46.30, 42.54),
    "GOOG": Plan(283.51, 292.66, 271.60, 295.77, 284.36),
    "MRVL": Plan(162.43, 179.65, 158.77, 207.03, 164.62),
    "MKSI": Plan(195.30, 213.27, 191.56, 216.40, 203.36),
    "ACMR": Plan(36.50, 41.03, 35.72, 41.58, 35.72),
    "AMKR": Plan(30.36, 33.56, 28.94, 36.85, 30.98),
    "RDDT": Plan(111.75, 114.02, 110.90, 164.94, 107.84),
    "CRWV": Plan(53.00, 52.05, 45.49, 58.72, None),
}


def r_multiple(entry: float, stop: float, target: float) -> float:
    """Return reward per unit of risk between entry and target."""
    return (target - entry) / (entry - stop)


def p_breakeven(r1: float) -> float:
    """Return the win rate at which a 1R risk with payoff r1 breaks even."""
    return 1.0 / (1.0 + r1)


def main() -> None:
    print(f"{'ticker':<7}{'live':>9}{'gate':>9}{'stop':>9}{'TP1':>9}"
          f"{'R1':>7}{'p_be':>8}{'to_gate%':>10}{'kill':>9}{'buffer%':>9}")
    for name, p in PLANS.items():
        r1 = r_multiple(p.gate, p.stop, p.tp1)
        gap = (p.gate / p.live - 1.0) * 100.0
        kill_col = "n/a" if p.kill is None else f"{p.kill:.2f}"
        if p.kill is None:
            buffer_col = "n/a"
        else:
            buffer_col = f"{((p.live / p.kill) - 1.0) * 100:+.2f}%"
        print(f"{name:<7}{p.live:>9.2f}{p.gate:>9.2f}{p.stop:>9.2f}{p.tp1:>9.2f}"
              f"{r1:>7.2f}{p_breakeven(r1) * 100:>7.1f}%{gap:>9.2f}%"
              f"{kill_col:>9}{buffer_col:>9}")

    print("\nKill status (live vs invalidation):")
    for name, p in PLANS.items():
        if p.kill is None:
            continue
        state = "BREACHED" if p.live < p.kill else "intact"
        print(f"{name:<7} kill {p.kill:>7.2f}  live {p.live:>7.2f}  {state}")

    print("\nSizing at the gate under the 4% cap:")
    for name, p in PLANS.items():
        shares = int(CAP_4PCT // p.gate)
        risk = shares * (p.gate - p.stop)
        print(f"{name:<7} {shares:>2} sh @ {p.gate:>7.2f} = ${shares * p.gate:>6.0f}  "
              f"risk ${risk:>6.2f} = {risk / RISK_UNIT * 100:>5.1f}% of unit")


if __name__ == "__main__":
    main()
