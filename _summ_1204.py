#!/usr/bin/env python3
"""Compact print of an entry_data_pull.py JSON payload for the 04:30 expert review."""

import json
import sys


def format_bar(bar: dict) -> str:
    return (
        f"   {bar['d']} O{bar['o']} H{bar['h']} L{bar['l']} "
        f"C{bar['c']} vr{bar['vr']}"
    )


def format_ticker(ticker: str, data: dict) -> list[str]:
    if "error" in data:
        return [f"{ticker} ERROR {data['error']}"]
    lines = [
        f"{ticker} {data['source']} last={data['last_date']} "
        f"C={data['close']} O={data['open']} H={data['high']} L={data['low']} "
        f"vr={data['vol_ratio']} rsiW={data['rsi_wilder']} atr={data['atr14']} "
        f"sma20={data['sma20']} sma50={data['sma50']}"
    ]
    lines.extend(format_bar(bar) for bar in data["bars"])
    return lines


def main() -> None:
    payload = json.load(open(sys.argv[1]))
    for ticker, data in payload.items():
        for line in format_ticker(ticker, data):
            print(line)


if __name__ == "__main__":
    main()
