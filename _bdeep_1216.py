#!/usr/bin/env python3
"""Deep dive on UAL (stop 0.23 ATR from close) and NVDA/NVDU (new 6m lows), plus OPEN."""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
with open(f"{SCRIPTS}/_bars_1216.json") as handle:
    bars = json.load(handle)

for ticker in ["UAL", "NVDA", "NVDU", "OPEN", "FBK", "BCC", "WTM", "AMZN", "GPI", "RDDT"]:
    row = bars[ticker]
    last = row["last"]
    print(f"\n===== {ticker} =====")
    print(f"close={last['close']} open={last['open']} high={last['high']} low={last['low']} "
          f"vol={last['volume']:,} volratio={row['vol_ratio']}x")
    print(f"RSIw={row['rsi_wilder']} ATR={row['atr14']} ({row['atr_pct']}%) "
          f"closeLoc={row['close_loc_pct']}%")
    print(f"sma20={row['sma20']} sma50={row['sma50']} sma100={row['sma100']} ema200={row['ema200']}")
    print(f"lo20={row['low20']} lo6m={row['low6m']} hi20={row['high20']} hi6m={row['high6m']}")
    if ticker == "UAL":
        print("--- UAL 11-15 Dec sequence ---")
        for bar in row["bars_last12"][-5:]:
            span = bar["high"] - bar["low"]
            loc = (bar["close"] - bar["low"]) / span * 100 if span > 0 else 0
            print(f"  {bar['date']} O={bar['open']:.2f} H={bar['high']:.2f} "
                  f"L={bar['low']:.2f} C={bar['close']:.2f} closeLoc={loc:.1f}% V={bar['volume']:,}")
    if ticker in ("NVDA", "NVDU"):
        print("--- 6m low context ---")
        print(f"  prior low before today: check")
        for bar in row["bars_last12"][-6:]:
            print(f"  {bar['date']} C={bar['close']:.2f} L={bar['low']:.2f}")
