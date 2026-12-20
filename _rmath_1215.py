#!/usr/bin/env python3
"""Trigger check + R-multiple arithmetic for the 15 Dec 2026 panel.

Answers: did the armed sleeve orders (AVGO 353.27 / UAL 113.83) fill on the
14 Dec session, and what does the tape say about the fill quality.
"""
import json

PREP = "/root/.hermes/profiles/trader/cache/scratch/prep_1215.json"
ORDERS = {
    "AVGO": {"buy_stop": 353.27, "stop": 329.40, "tp1": 381.91, "tp2": 412.94},
    "UAL": {"buy_stop": 113.83, "stop": 106.87, "tp1": 122.18, "tp2": 131.23},
}


def r_multiple(entry, stop, target):
    risk = entry - stop
    return round((target - entry) / risk, 2), round(100.0 / (1.0 + (target - entry) / risk), 1)


def main():
    rows = json.load(open(PREP))
    for ticker, order in ORDERS.items():
        row = rows[ticker]
        stop = order["stop"]
        entry = order["buy_stop"]
        triggered = row["high"] >= entry
        print(f"=== {ticker} ===")
        print(f"  buy-stop ${entry} | 14 Dec high ${row['high']} low ${row['low']} "
              f"close ${row['close']}")
        print(f"  TRIGGERED: {triggered}")
        if triggered:
            print(f"  fill at ${entry}; close ${row['close']} = "
                  f"{round((row['close'] / entry - 1) * 100, 2)}% from fill")
            risk = entry - stop
            print(f"  risk/sh ${round(risk, 2)} = {round(risk / row['atr14'], 2)} ATR "
                  f"({row['atr_pct']}% ATR)")
            print(f"  unrealized: {round((row['close'] - entry) * 0.209, 2)} "
                  f"(AVGO 0.209 sh) / {round((row['close'] - entry) * 0.718, 2)} (UAL 0.718 sh)")
            print(f"  stop ${stop} is {round((row['close'] / stop - 1) * 100, 2)}% below close")
            for name, target in (("TP1", order["tp1"]), ("TP2", order["tp2"])):
                r_val, p_be = r_multiple(entry, stop, target)
                print(f"  {name} ${target}: R {r_val}, p_be {p_be}%")
            print(f"  close_loc {row['close_loc']}% of range, vol {row['vol_x']}x, "
                  f"RSI(W) {row['rsi_w']}")
        print()


if __name__ == "__main__":
    main()
