#!/usr/bin/env python3
"""Structural levels: prior-swing low (spring candidate), last-bar low, 20d low, VPOC/VAH/VAL, R geometry."""
import json
B = json.load(open("_scan16_bars.json"))
VP = json.load(open("_scan16_vp.json"))
for t in ["ENR","EPAM","CHD","POOL","CAH","RYAN","EXR","HAYW","LLY","SIGI"]:
    b = B[t]; v = VP[t]
    bars = b["bars_last12"]
    px = b["last"]["close"]
    atr = b["atr14"]
    lowbar = b["last"]["low"]
    print("=== %s  px=%.2f  ATR=%.2f  VPOC=%.2f VAH=%.2f VAL=%.2f  sma20=%.2f sma50=%.2f ema200=%.2f"
          % (t, px, atr, v["poc3m"], v["va_high"], v["va_low"], b["sma20"], b["sma50"], b["ema200"]))
    print("    last bar: O=%.2f H=%.2f L=%.2f C=%.2f V=%d clv=%.1f%%"
          % (b["last"]["open"], b["last"]["high"], lowbar, px, b["last"]["volume"], b["close_loc_pct"]))
    print("    20d low=%.2f 20d high=%.2f 10d low=%.2f 10d high=%.2f 5d low=%.2f 5d high=%.2f"
          % (v["low20"], v["high20"], v["low10"], v["high10"], v["low5"], v["high5"]))
    print("    12 bars: " + " | ".join("%s L=%.2f H=%.2f C=%.2f" % (x["date"][5:], x["low"], x["high"], x["close"]) for x in bars))
