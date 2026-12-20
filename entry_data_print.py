#!/usr/bin/env python3
"""Print a compact text summary of entry_data_pull.py output for expert prompts."""

import json
import sys

DATA_PATH = "/root/.hermes/profiles/trader/cache/scratch/entry_data.json"
WANTED = ["SPY", "ACMR", "AMZN", "GOOG", "CRWV", "AMKR", "RDDT", "GDDY"]


def format_ticker(symbol: str, data: dict) -> str:
    if "error" in data:
        return f"{symbol}: ERROR {data['error']}"
    close_low = data["close"] - data["low"]
    bar_range = data["high"] - data["low"]
    close_position = round(close_low / bar_range * 100, 1) if bar_range else 0.0
    range_pct = round(bar_range / data["close"] * 100, 2)
    head = (
        f"=== {symbol} ({data['source']}) last bar {data['last_date']} ===\n"
        f"O {data['open']} H {data['high']} L {data['low']} C {data['close']} | "
        f"vol {data['vol_ratio']}x | RSIw {data['rsi_wilder']} | ATR14 {data['atr14']} | "
        f"SMA20 {data['sma20']} | SMA50 {data['sma50']}\n"
        f"bar range {range_pct}% of price | close at {close_position}% of bar"
    )
    bars = [
        f"   {b['d']} O{b['o']} H{b['h']} L{b['l']} C{b['c']} vr{b['vr']}"
        for b in data["bars"]
    ]
    return "\n".join([head] + bars)


def main() -> None:
    payload = json.load(open(DATA_PATH))
    lines = [format_ticker(s, payload[s]) for s in WANTED if s in payload]
    print("\n\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
