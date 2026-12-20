#!/usr/bin/env python3
"""Verify the panel's arithmetic challenges before publishing any verdict."""
import json

CONTEXT_PATH = "/root/.hermes/profiles/trader/scripts/_ctx_1207.json"

with open(CONTEXT_PATH) as handle:
    ctx = json.load(handle)


def geometry(label: str, entry: float, stop: float, tp1: float, tp2: float) -> None:
    distance = entry - stop
    if distance <= 0:
        print(f"{label}: ENTRY {entry} / STOP {stop} -> INVALID (stop not below entry)")
        return
    r1 = (tp1 - entry) / distance
    r2 = (tp2 - entry) / distance
    print(
        f"{label}: entry {entry} stop {stop} (dist {distance:.2f}, "
        f"{distance / ctx['GOOG']['atr14']:.2f} ATR) tp1 {tp1} tp2 {tp2} -> "
        f"R1 {r1:.2f} (p_be {100 / (1 + r1):.1f}%), R2 {r2:.2f} "
        f"(p_be {100 / (1 + r2):.1f}%)"
    )


print("=== CHALLENGE 1: my briefed GOOG alt geometry ===")
print("I briefed: entry 292.46, stop 278.50, TP1 292.46, TP2 305.00, claiming R1 3.30")
geometry("as briefed ", 292.46, 278.50, 292.46, 305.00)
print("  -> Expert 1 is CORRECT: TP1 == entry means R1 = 0.00, not 3.30.")
print("  -> My '3.30' came from computing (292.46-281.75)/(281.75-278.50) = "
      f"{(292.46 - 281.75) / (281.75 - 278.50):.2f} — i.e. R of the BREAKOUT to the gate "
      "measured from Friday's close, mislabelled as an entry-vs-stop R multiple.")
print("     Same class of error the skill warns about (AMZN TP1 275.34 vs 267.74 on 04 Dec).\n")

print("=== CHALLENGE 2: GOOG re-qualification level from Expert 1 (close > 298.15) ===")
geometry("Entry 298.15 ", 298.15, 285.41, 312.81, 328.14)
print("=== CHALLENGE 3: GOOG honest variant (entry 292.46, stop 285.41) ===")
geometry("Entry 292.46 ", 292.46, 285.41, 305.00, 312.81)

print("\n=== CHALLENGE 4: AMZN stop placement dispute ===")
for stop, label in [(251.15, "prior stop   "), (252.33, "Expert2 struct")]:
    distance = 256.00 - stop
    r1 = (267.74 - 256.00) / distance
    print(f"{label}: entry 256.00 stop {stop} (dist {distance:.2f}, "
          f"{distance / ctx['AMZN']['atr14']:.2f} ATR) -> R1 {r1:.2f} (p_be {100 / (1 + r1):.1f}%)")
print("Expert 2 states contrast area low 252.33 is '0.23 ATR under close', but close is 254.52: "
      f"{(254.52 - 252.33) / ctx['AMZN']['atr14']:.2f} ATR, and stop-under-entry dist 3.67 = "
      f"{(256.00 - 252.33) / ctx['AMZN']['atr14']:.2f} ATR — tighter than 251.15, not wider. "
      "Expert 1 flagged the 0.50 ATR stop as TOO TIGHT; Expert 2 proposes an even tighter one.")

print("\n=== CHALLENGE 5: Expert 2 GOOG 're-test of 272-276' blocker ===")
distance = 288.00 - 267.50
r1 = (292.46 - 288.00) / distance
print(f"entry 288.00 stop 267.50 (dist {distance:.2f} = "
      f"{distance / ctx['GOOG']['atr14']:.2f} ATR) tp1 292.46 -> R1 {r1:.2f}, "
      f"p_be {100 / (1 + r1):.1f}% — sub-1R, structurally unprofitable")

print("\n=== REGIME GATE ===")
spy = ctx["SPY"]["price"]
print(f"SPY {spy} vs gate 732.71 = {(spy / 732.71 - 1) * 100:+.2f}% -> "
      f"{'CLEARED' if spy > 732.71 else 'BROKEN'}")

print("\n=== VOLUME CROSS-SECTION DISPERSION (Expert 3 claim) ===")
volume_multiple = {
    "GOOG": 0.78, "AMZN": 0.79, "AMKR": 0.64, "ACMR": 0.77,
    "CRWV": 0.73, "GDDY": 0.95, "RDDT": 0.87,
}
values = list(volume_multiple.values())
mean = sum(values) / len(values)
variance = sum((v - mean) ** 2 for v in values) / (len(values) - 1)
print(f"n={len(values)} mean {mean:.3f} sd {variance ** 0.5:.3f} max {max(values)} "
      f"min {min(values)} cleared_1.0x={sum(1 for v in values if v >= 1.0)}")
