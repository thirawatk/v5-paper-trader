#!/usr/bin/env python3
"""Re-derive every R multiple and breakeven probability under review, to audit
conflicting expert arithmetic before the verdict is written."""

CAPITAL = 7326.71
RISK_UNIT = CAPITAL * 0.01
NOTIONAL_CAP = CAPITAL * 0.04


def breakeven_win_rate(reward_risk: float) -> float:
    """Win rate at which expectancy is zero for a reward:risk ratio."""
    return round(100 / (1 + reward_risk), 1)


def audit(label: str, entry: float, stop: float, tp1: float, tp2: float) -> None:
    stop_distance = entry - stop
    r1 = (tp1 - entry) / stop_distance
    r2 = (tp2 - entry) / stop_distance
    shares_risk = int(RISK_UNIT // stop_distance)
    shares_cap = int(NOTIONAL_CAP // entry)
    shares = max(0, min(shares_risk, shares_cap))
    print(
        f"{label}: entry {entry} stop {stop} | stop_dist {stop_distance:.2f} "
        f"R1 {r1:.2f} (pBE {breakeven_win_rate(r1)}%) R2 {r2:.2f} "
        f"| shares {shares} risk ${shares * stop_distance:.2f} "
        f"({shares * stop_distance / CAPITAL * 100:.2f}%)"
    )


def main() -> None:
    audits = [
        ("AMZN breakout", 261.19, 251.15, 267.74, 275.34),
        ("AMZN pullback", 255.70, 251.15, 267.74, 275.34),
        ("AMZN pullback wide-stop", 255.70, 254.00, 267.74, 275.34),
        ("GOOG as written", 292.46, 275.40, 312.81, 328.14),
        ("GOOG tight stop 284.00", 292.46, 284.00, 312.81, 328.14),
        ("AMKR as written", 37.24, 34.44, 42.36, 48.31),
        ("ACMR as written", 47.43, 41.63, 55.00, 57.83),
        ("ACMR tight stop 44.90", 47.43, 44.90, 55.00, 57.83),
        ("CRWV at 52.86 trigger", 52.86, 45.60, 63.65, 64.33),
        ("CRWV at 54.62 market", 54.62, 45.60, 63.65, 64.33),
        ("CRWV re-based 56.93", 56.93, 52.11, 63.65, 64.33),
    ]
    for label, entry, stop, tp1, tp2 in audits:
        audit(label, entry, stop, tp1, tp2)


if __name__ == "__main__":
    main()
