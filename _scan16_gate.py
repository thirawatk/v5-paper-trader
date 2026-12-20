#!/usr/bin/env python3
"""Check each candidate: green candle? close location? trigger state? day-trajectory vs prior sessions."""
import json
B = json.load(open("_scan16_bars.json"))
for t in ["ENR","EPAM","CHD","POOL","CAH","RYAN","EXR","HAYW","LLY","SIGI"]:
    b = B[t]
    last = b["last"]
    prev = b["bars_last12"][-2]
    green = last["close"] > last["open"]
    above_prev = last["close"] > prev["close"]
    print("%-6s close=%8.2f open=%8.2f green=%s  vs_prev=%+.2f%%  clv=%5.1f%%  vol=%.2fx  rsiW=%5.2f  atr=%5.2f  gap=%s"
          % (t, last["close"], last["open"], green, b["chg_pct"], b["close_loc_pct"], b["vol_ratio"], b["rsi_wilder"], b["atr14"], "Y" if abs(last["open"]-prev["close"])/prev["close"]>0.01 else "N"))
