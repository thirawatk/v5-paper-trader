#!/usr/bin/env python3
"""Print the 16 Dec panel snapshot from _bars_1216.json."""
import json

with open("/root/.hermes/profiles/trader/scripts/_bars_1216.json") as handle:
    data = json.load(handle)

for ticker, row in data.items():
    if "error" in row:
        print(f"{ticker} ERROR {row['error']}")
        continue
    last = row["last"]
    print(
        f"{ticker:5} {row['last_date']} C={last['close']:9.2f} {row['chg_pct']:+6.2f}% "
        f"RSIw={row['rsi_wilder']:6.2f} ATR={row['atr14']:8.2f} ({row['atr_pct']:5.2f}%) "
        f"loc={row['close_loc_pct']:5.1f}% vol={row['vol_ratio']:.2f}x "
        f"sma20={row['sma20']} ema200={row['ema200']} hi20={row['high20']} "
        f"lo20={row['low20']} lo6m={row['low6m']} hi6m={row['high6m']}"
    )
