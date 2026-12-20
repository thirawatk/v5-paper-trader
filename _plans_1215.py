#!/usr/bin/env python3
"""R-multiple and stop-ATR arithmetic for every candidate level discussed.

Prints, for each plan: risk per share, stop in ATR units, R at TP1/TP2, and
breakeven probability, so a mispriced payoff is visible at a glance.
"""
import json

PREP = "/root/.hermes/profiles/trader/cache/scratch/prep_1215.json"

# entry, stop, tp1, tp2 — from the 14 Dec 3-expert panel and the 14 Dec stage-1 sleeve
PLANS = [
    ("AVGO", "sleeve fill (14 Dec)", 353.27, 329.40, 381.91, 412.94),
    ("UAL", "sleeve fill (14 Dec)", 113.83, 106.87, 122.18, 131.23),
    ("FBK", "reclaim 14 Dec bar high", 47.27, 44.25, 50.43, 52.14),
    ("ACMR", "contingent arm", 38.75, 36.30, 41.58, 43.36),
    ("OPEN", "capitulation close", 1.05, 0.92, 1.19, 1.30),
    ("GEV", "shakeout-buy", 726.59, 684.66, 850.0, 950.0),
    ("MRVL", "bounce reclaim", 160.00, 147.36, 188.79, 200.0),
    ("CRWV", "reclaim SMA20", 46.23, 39.52, 52.00, 56.93),
]


def atr_units(risk, atr):
    return round(risk / atr, 2) if atr else None


def p_breakeven(r_value):
    return round(100.0 / (1.0 + r_value), 1)


def main():
    rows = json.load(open(PREP))
    for ticker, label, entry, stop, tp1, tp2 in PLANS:
        row = rows[ticker]
        atr = row["atr14"]
        risk = entry - stop
        r1 = round((tp1 - entry) / risk, 2)
        r2 = round((tp2 - entry) / risk, 2)
        gap_loss = round(-(risk + atr) / risk, 2)
        pct_from_close = round((entry / row["close"] - 1) * 100, 2)
        print(f"{ticker} — {label}")
        print(f"  entry ${entry} (vs close ${row['close']}, {pct_from_close:+.2f}%) | "
              f"stop ${stop} | risk/sh ${round(risk, 2)} = {atr_units(risk, atr)} ATR "
              f"(ATR ${atr}, {row['atr_pct']}%)")
        print(f"  TP1 ${tp1}: R {r1}, p_be {p_breakeven(r1)}% | "
              f"TP2 ${tp2}: R {r2}, p_be {p_breakeven(r2)}%")
        print(f"  one-ATR gap through stop = {gap_loss}R | "
              f"stop {round((stop / row['close'] - 1) * 100, 2)}% from close")
        print()


if __name__ == "__main__":
    main()
