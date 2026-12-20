#!/usr/bin/env python3
"""Sizing check: 1% risk unit vs 4% single-name notional cap, and a 15% cap variant."""
import json
B = json.load(open("_scan16_bars.json"))
UNIT = 107.0  # 1% of ~$10,700 notional book; cap variable
CAP4 = 293.0
CAP15 = 1605.0
for t in ["ENR","EPAM","CHD","POOL","CAH","RYAN","EXR","HAYW","LLY","SIGI"]:
    px = B[t]["last"]["high"]
    risk = px - B[t]["last"]["low"]
    sh = int(UNIT // risk)
    print("%-5s trig=%8.2f risk/sh=%6.2f -> %2d sh = $%7.2f (cap4 $%.0f ok=%s) real risk $%.2f (%.2f%% of unit)"
          % (t, px, risk, sh, sh*px, CAP4, sh*px <= CAP4, sh*risk, sh*risk/UNIT*100))
