#!/usr/bin/env python3
"""Structural pre-screen: is there a Wyckoff-valid structural level that produces R1>=1.0?"""
import json
B = json.load(open("_scan16_bars.json"))
VP = json.load(open("_scan16_vp.json"))
for t in ["ENR","EPAM","CHD","POOL","CAH","RYAN","EXR","HAYW","LLY","SIGI"]:
    b = B[t]; v = VP[t]
    px = b["last"]["close"]; atr = b["atr14"]
    last_low = b["last"]["low"]; prev_low = b["bars_last12"][-2]["low"]
    # trigger = above last bar high (stop-order discipline)
    trig = b["last"]["high"]
    # structural stop = last bar low (tight) or 10d low (wider)
    for label, stop in [("last-bar low", last_low), ("10d low", v["low10"]), ("20d low", v["low20"])]:
        risk = trig - stop
        if risk <= 0: continue
        atrx = risk / atr
        tps = {"VPOC": v["poc3m"], "VAH": v["va_high"], "20d high": v["high20"], "sma20": b["sma20"], "sma50": b["sma50"]}
        rr = {k: round((val-trig)/risk, 2) for k, val in tps.items() if val > trig}
        print("%-5s trig=%8.2f stop=%8.2f (%s) risk=%6.2f = %.2f ATR | R: %s" % (t, trig, stop, label, risk, atrx, rr))
    print()
