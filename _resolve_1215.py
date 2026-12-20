#!/usr/bin/env python3
"""Resolve the expert disagreement on stop distance in ATR units.

Thorp measured from the CLOSE; the panel brief measured from the FILL. Both
are printed so the review quotes the right one for the right question.
"""
import json

PREP = "/root/.hermes/profiles/trader/cache/scratch/prep_1215.json"
POSITIONS = {
    "AVGO": {"fill": 353.27, "stop": 329.40, "shares": 0.2144},
    "UAL": {"fill": 113.83, "stop": 106.87, "shares": 0.7354},
}


def main():
    rows = json.load(open(PREP))
    for ticker, pos in POSITIONS.items():
        row = rows[ticker]
        atr = row["atr14"]
        close = row["close"]
        risk_from_fill = pos["fill"] - pos["stop"]
        risk_from_close = close - pos["stop"]
        print(f"=== {ticker} ===")
        print(f"  ATR14 ${atr} | close ${close} | fill ${pos['fill']} | stop ${pos['stop']}")
        print(f"  from FILL : risk ${round(risk_from_fill, 2)} = "
              f"{round(risk_from_fill / atr, 2)} ATR")
        print(f"  from CLOSE: risk ${round(risk_from_close, 2)} = "
              f"{round(risk_from_close / atr, 2)} ATR")
        print(f"  open P&L  : ${round((close - pos['fill']) * pos['shares'], 2)} "
              f"on {pos['shares']} sh = "
              f"{round((close / pos['fill'] - 1) * 100, 2)}%")
        print(f"  distance from close to stop: "
              f"{round((close / pos['stop'] - 1) * 100, 2)}%")
        print()


if __name__ == "__main__":
    main()
