#!/usr/bin/env python3
"""Verify sizing and R:R arithmetic for the 3-expert verdict table."""

EQUITY = 7326.71
RISK_UNIT = 0.01 * EQUITY
NOTIONAL_CAP = 0.04 * EQUITY


def size_for(price: float, stop: float) -> tuple[int, float, float, float]:
    """Return (shares, risk_dollars, risk_pct, notional)."""
    stop_distance = price - stop
    shares_by_risk = int(RISK_UNIT // stop_distance)
    shares_by_cap = int(NOTIONAL_CAP // price)
    shares = max(1, min(shares_by_risk, shares_by_cap))
    risk_dollars = shares * stop_distance
    return shares, round(risk_dollars, 2), round(risk_dollars / EQUITY * 100, 3), round(shares * price, 2)


def rr(price: float, stop: float, target: float) -> float:
    return round((target - price) / (price - stop), 2)


CANDIDATES = {
    "GOOG": {"price": 292.40, "stop": 275.40, "tp1": 312.81, "tp2": 328.14, "atr": 11.39},
    "AMZN": {"price": 262.50, "stop": 251.15, "tp1": 267.74, "tp2": 275.34, "atr": 10.04},
    "ACMR": {"price": 47.50, "stop": 41.63, "tp1": 55.00, "tp2": 57.83, "atr": 4.36},
    "CRWV": {"price": 53.31, "stop": 45.60, "tp1": 63.65, "tp2": 64.33, "atr": 6.18},
    "AMKR": {"price": 36.10, "stop": 33.64, "tp1": 42.36, "tp2": 48.31, "atr": 2.81},
}

print(f"equity {EQUITY} | risk unit {RISK_UNIT:.2f} | notional cap {NOTIONAL_CAP:.2f}\n")
print(f"{'Tkr':5} {'Entry':>7} {'Stop':>7} {'StopATR':>8} {'Shares':>6} "
      f"{'Risk$':>7} {'Risk%':>6} {'R(TP1)':>7} {'R(TP2)':>7}")
for ticker, c in CANDIDATES.items():
    shares, risk_d, risk_pct, _ = size_for(c["price"], c["stop"])
    stop_atr = round((c["price"] - c["stop"]) / c["atr"], 2)
    print(
        f"{ticker:5} {c['price']:>7.2f} {c['stop']:>7.2f} {stop_atr:>8.2f} {shares:>6} "
        f"{risk_d:>7.2f} {risk_pct:>6.3f} {rr(c['price'], c['stop'], c['tp1']):>7.2f} "
        f"{rr(c['price'], c['stop'], c['tp2']):>7.2f}"
    )

print("\n--- Trigger distance from 02 Dec close ---")
CLOSES = {
    "GOOG": (288.49, 292.46),
    "AMZN": (262.47, 261.19),
    "ACMR": (45.14, 47.43),
    "CRWV": (52.11, 52.86),
    "AMKR": (34.67, 37.23),
}
for ticker, (close, trigger) in CLOSES.items():
    pct = (trigger - close) / close * 100
    print(f"{ticker:5} close {close:>7.2f} trigger {trigger:>7.2f} = {pct:+.2f}%")
