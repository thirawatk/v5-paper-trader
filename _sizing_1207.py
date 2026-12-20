#!/usr/bin/env python3
"""Compute sizing and R geometry for every plan the panel will review."""
import json

CONTEXT_PATH = "/root/.hermes/profiles/trader/scripts/_ctx_1207.json"
RISK_UNIT = 73.27      # 1% of $7,326.71
NOTIONAL_CAP = 293.07  # 4% of $7,326.71
CASH = 7326.71

with open(CONTEXT_PATH) as handle:
    ctx = json.load(handle)


def describe_entry_gate(price: float, gate: float | None, gate_volx: float | None) -> str:
    if gate is None:
        return "no close gate (pullback/limit zone rules)"
    return f"gate {gate} on {gate_volx}x ({(gate / price - 1) * 100:+.2f}% away)"


def report(name, price, stop, tp1, tp2, gate=None, gate_volx=None):
    stop_distance = price - stop
    if stop_distance <= 0:
        print(f"{name}: px {price} stop {stop} -> STOP ABOVE PRICE, plan VOID "
              f"({describe_entry_gate(price, gate, gate_volx)})")
        return
    r1 = (tp1 - price) / stop_distance
    r2 = (tp2 - price) / stop_distance
    by_cap = int(NOTIONAL_CAP // price)
    by_risk = int(RISK_UNIT // stop_distance)
    size = min(by_cap, by_risk)
    risk = size * stop_distance
    print(
        f"{name}: px {price} stop {stop} (dist {stop_distance:.2f}, "
        f"{stop_distance / ctx[name]['atr14']:.2f} ATR) | "
        f"R1 {r1:.2f} (p_be {100 / (1 + r1):.1f}%) R2 {r2:.2f} | "
        f"{describe_entry_gate(price, gate, gate_volx)} | "
        f"size cap {by_cap} risk {by_risk} -> {size} sh, risk ${risk:.2f} "
        f"({risk / CASH * 100:.2f}%), notional ${size * price:.2f} "
        f"({size * price / CASH * 100:.2f}%)"
    )


print(f"CASH {CASH} | 1% risk unit ${RISK_UNIT} | 4% cap ${NOTIONAL_CAP}\n")

print("--- GOOG (re-based to Friday close 281.75) ---")
report("GOOG", 281.75, 284.00, 312.81, 328.14, 292.46, 1.3)
print("  ^ prior review's stop 284.00 now sits ABOVE the close")
report("GOOG", 281.75, 278.50, 292.46, 305.00, 292.46, 1.3)
print("  ^ alt: stop under Friday low 279.71")

print("\n--- AMZN (pullback only) ---")
report("AMZN", 256.00, 251.15, 267.74, 275.34)
print("  zone 255.50-259.47; Friday close 254.52 is 0.39% BELOW zone bottom")

print("\n--- AMKR ---")
report("AMKR", 33.31, 34.44, 42.36, 48.31, 37.24, 1.5)
print("  ^ prior review's stop 34.44 now sits ABOVE the close")
report("AMKR", 33.31, 31.10, 37.24, 42.36, 37.24, 1.5)

print("\n--- ACMR ---")
report("ACMR", 41.62, 44.90, 55.00, 57.83, 47.43, 1.3)
print("  ^ prior review's stop 44.90 now sits ABOVE the close")
report("ACMR", 41.62, 39.20, 45.27, 47.43, 47.43, 1.3)

print("\n--- CRWV ---")
report("CRWV", 47.94, 52.11, 63.65, 64.33, 56.93, 1.2)
print("  ^ prior review's stop 52.11 now sits ABOVE the close (plan was already retired)")

print("\n--- GDDY ---")
print("  no stop (no entry). needs close > 105.74 on >=1.2x AND SMA20 106.10 first")

print("\n--- OPEN (watch; alert job 8bde3f598c38 owns the levels) ---")
report("OPEN", 1.11, 1.05, 1.44, 1.80, 1.44, 1.5)
