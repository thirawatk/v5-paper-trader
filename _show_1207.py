#!/usr/bin/env python3
"""Print the panel context that was truncated from the first run's tail."""
import json

CONTEXT_PATH = "/root/.hermes/profiles/trader/scripts/_ctx_1207.json"
TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS"]

with open(CONTEXT_PATH) as handle:
    context = json.load(handle)

for ticker in TICKERS:
    data = context[ticker]
    if "error" in data:
        print(f"{ticker}: ERROR {data['error']}")
        continue
    print(
        f"=== {ticker} {data['last_ts']} C={data['price']} chg={data['chg%']:+.2f}% "
        f"RSIw={data['wilder_rsi14']} ATR={data['atr14']}({data['atr%']}%) "
        f"SMA20={data['sma20']} SMA50={data['sma50']} SMA100={data['sma100']} "
        f"20dH={data['20d_high']} 20dL={data['20d_low']}"
    )
    for bar in data["bars"]:
        print(
            f"   {bar['date']} O{bar['O']} H{bar['H']} L{bar['L']} C{bar['C']} "
            f"loc{bar['closeloc%']}% rng{bar['range%']}% vol{bar['volx']}x"
        )
