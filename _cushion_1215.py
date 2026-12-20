#!/usr/bin/env python3
"""Remaining-cushion arithmetic for the two filled sleeve positions.

Answers the actual question the panel must rule on: not "what was the risk at
fill" but "what is left to lose from here, and does holding still pay".
"""
import json

PREP = "/root/.hermes/profiles/trader/cache/scratch/prep_1215.json"
POSITIONS = {
    "AVGO": {"fill": 363.27 - 10, "stop": 329.40, "shares": 0.2144,
             "tp1": 381.91, "tp2": 412.94},
    "UAL": {"fill": 113.83, "stop": 106.87, "shares": 0.7354,
            "tp1": 122.18, "tp2": 131.23},
}


def p_breakeven(r_value):
    return round(100.0 / (1.0 + r_value), 1)


def main():
    rows = json.load(open(PREP))
    for ticker, pos in POSITIONS.items():
        row = rows[ticker]
        close = row["close"]
        stop = pos["stop"]
        remaining_risk = close - stop
        print(f"=== {ticker} (remaining exposure from close ${close}) ===")
        for name, target in (("TP1", pos["tp1"]), ("TP2", pos["tp2"])):
            r_rem = round((target - close) / remaining_risk, 2)
            print(f"  {name} ${target}: R from close = {r_rem} "
                  f"(p_be {p_breakeven(r_rem)}%)")
        print(f"  downside to stop: ${round(remaining_risk * pos['shares'], 2)} "
              f"({round((stop / close - 1) * 100, 2)}%)")
        print(f"  already at: {round((close / pos['fill'] - 1) * 100, 2)}% "
              f"(${round((close - pos['fill']) * pos['shares'], 2)})")
        print()


if __name__ == "__main__":
    main()
