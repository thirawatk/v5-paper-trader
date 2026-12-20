#!/usr/bin/env python3
"""Entry geometry for the 04 Dec 2026 FULL-mode expert review.

Computes stop distance, R multiples, candidate sizes under the desk's
1% risk unit and 4% single-name notional cap, and volume-gate status.
"""

CAPITAL = 7326.71
RISK_UNIT = CAPITAL * 0.01
NOTIONAL_CAP = CAPITAL * 0.04

# ticker: (trigger_level, gate_volume_ratio, stop, tp1, tp2, atr, last_close, last_vr)
CANDIDATES = {
    "ACMR": (47.43, 1.2, 41.63, 55.00, 57.83, 4.20, 45.95, 0.71),
    "AMKR": (37.24, 1.3, 34.44, 42.36, 48.31, 2.76, 36.24, 0.60),
    "CRWV": (52.86, 1.2, 45.60, 63.65, 64.33, 6.11, 54.62, 0.63),
    "GOOG": (292.46, 1.3, 275.40, 312.81, 328.14, 10.81, 287.74, 0.55),
    "AMZN": (261.19, 1.3, 251.15, 275.34, 275.34, 9.84, 258.78, 0.68),
    "AMZN_PULLBACK": (255.70, 1.3, 251.15, 267.74, 275.34, 9.84, 258.78, 0.68),
    "GDDY": (105.74, 1.2, None, None, None, 4.62, 98.15, 1.28),
}


def size_for(entry: float, stop: float) -> tuple[int, float, float]:
    stop_distance = entry - stop
    shares_risk = int(RISK_UNIT // stop_distance)
    shares_cap = int(NOTIONAL_CAP // entry)
    shares = max(0, min(shares_risk, shares_cap))
    return shares, round(shares * stop_distance, 2), round(shares * entry, 2)


def report(ticker: str, entry: float, gate: float, stop, tp1, tp2, atr, last, last_vr) -> None:
    distance_pct = (entry / last - 1) * 100
    header = (
        f"{ticker}: entry {entry} ({distance_pct:+.2f}% away) gate {gate}x "
        f"last_vr {last_vr}x atr {atr}"
    )
    if stop is None:
        print(f"{header} -- no plan armed")
        return
    stop_distance = entry - stop
    shares, risk, notional = size_for(entry, stop)
    r1 = (tp1 - entry) / stop_distance
    r2 = (tp2 - entry) / stop_distance
    print(
        f"{header} | stop {stop} ({stop_distance:.2f} = {stop_distance / atr:.2f} ATR) "
        f"R1 {r1:.2f} R2 {r2:.2f} | shares {shares} notional ${notional} "
        f"({notional / CAPITAL * 100:.2f}%) risk ${risk} ({risk / CAPITAL * 100:.2f}%)"
    )


def main() -> None:
    print(f"capital {CAPITAL} | 1% risk {RISK_UNIT:.2f} | 4% cap {NOTIONAL_CAP:.2f}\n")
    for ticker, values in CANDIDATES.items():
        report(ticker, *values)


if __name__ == "__main__":
    main()
