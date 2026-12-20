#!/usr/bin/env python3
"""Recompute R multiples from real bars so the panel reviews checked arithmetic.

R is (target - entry) / (entry - stop). Every TP prints its breakeven win rate
p = 1 / (1 + R) so a structurally unprofitable target is visible at a glance.
"""
import json

RISK_UNIT_DOLLARS = 73.27   # 1% of $7,326.71 book
NAME_CAP_DOLLARS = 293.07   # 4% single-name cap


def r_multiple(entry, stop, target):
    risk = entry - stop
    if risk <= 0:
        return None
    return (target - entry) / risk


def breakeven_win_rate(r_value):
    return None if r_value is None else 1.0 / (1.0 + r_value)


def size_shares(entry, stop):
    risk_per_share = entry - stop
    if risk_per_share <= 0:
        return 0
    by_risk = RISK_UNIT_DOLLARS / risk_per_share
    by_cap = NAME_CAP_DOLLARS / entry
    return int(min(by_risk, by_cap))


def evaluate(name, entry, stop, tp1, tp2):
    r1 = r_multiple(entry, stop, tp1)
    r2 = r_multiple(entry, stop, tp2)
    shares = size_shares(entry, stop)
    return {
        "name": name,
        "entry": entry,
        "stop": stop,
        "risk_per_share": round(entry - stop, 2),
        "tp1": tp1,
        "tp2": tp2,
        "R1": None if r1 is None else round(r1, 2),
        "R2": None if r2 is None else round(r2, 2),
        "p_be_1": None if r1 is None else round(breakeven_win_rate(r1) * 100, 1),
        "shares": shares,
        "notional": round(shares * entry, 2),
        "risk_dollars": round(shares * (entry - stop), 2),
        "risk_pct_of_book": round(shares * (entry - stop) / 7326.71 * 100, 3),
        "viable": bool(r1 is not None and r1 >= 1.0 and shares > 0),
    }


CANDIDATES = [
    evaluate("OPEN reclaim", 1.45, 1.30, 1.65, 1.85),
    evaluate("ACMR prior arm (40.35)", 40.35, 38.55, 44.09, 46.52),
    evaluate("ACMR lower shelf", 38.90, 37.60, 43.36, 46.52),
    evaluate("CRWV prior arm", 47.85, 44.45, 48.54, 50.52),
    evaluate("CRWV lower shelf", 44.60, 43.30, 47.70, 50.52),
]

print(json.dumps(CANDIDATES, indent=1))
print()
for c in CANDIDATES:
    print(f"{c['name']}: entry {c['entry']} stop {c['stop']} risk/sh ${c['risk_per_share']} "
          f"TP1 {c['tp1']} R1 {c['R1']} (p_be {c['p_be_1']}%) TP2 {c['tp2']} R2 {c['R2']} "
          f"-> {c['shares']} sh ${c['notional']} risk ${c['risk_dollars']} ({c['risk_pct_of_book']}%) "
          f"{'VIABLE' if c['viable'] else 'REJECT'}")
