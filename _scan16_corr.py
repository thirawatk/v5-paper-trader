#!/usr/bin/env python3
"""10-session pairwise return correlations + structural levels for the 16 Dec scan candidates."""
import json
import numpy as np

DATA = json.load(open("_scan16_ctx.json"))
TICKERS = ["ENR","EPAM","CHD","POOL","CAH","RYAN","EXR","HAYW","LLY","SIGI","SPY"]

ret = {}
for t in TICKERS:
    bars = DATA[t]["bars"]
    closes = [b["c"] for b in bars]
    ret[t] = [(closes[i]/closes[i-1]-1)*100 for i in range(1, len(closes))]

print("10-session pairwise correlations (n=%d returns)" % len(ret["SPY"]))
names = TICKERS
hdr = "         " + "".join("%7s" % n for n in names)
print(hdr)
for a in names:
    row = "%9s" % a
    for b in names:
        r = np.corrcoef(ret[a], ret[b])[0][1]
        row += "%7.2f" % r
    print(row)

print()
print("Correlation to SPY | name | ret10% |" )
spy = ret["SPY"]
for t in TICKERS[:-1]:
    r = np.corrcoef(ret[t], spy)[0][1]
    print("%-6s rSPY=%6.2f  ret10=%6.2f%%" % (t, r, sum(ret[t])))
