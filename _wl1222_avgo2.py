import json
bars = json.load(open("_wl1222_bars.json"))
c = json.load(open("_wl1222_calc.json"))
d = {r["t"]: r for r in c}

for t in ["AVGO","TXN","GOOG","MTZ","VLO","RDDT","ITRN"]:
    b = bars[t]
    r = d[t]
    # EMA200 proxy + VWAP-ish; 20d high/low, distance
    hi20, lo20 = r["hi20"], r["lo20"]
    print(f"{t}: px {r['px']} | rsi {r['rsi']} | atr {r['atr']} ({r['atr_pct']}%) | cLoc {r['closeLoc']}% | volx {r['volx']}")
    print(f"   sma20 {r['sma20']} sma50 {r['sma50']} sma100 {r['sma100']} sma200 {r['sma200']}")
    print(f"   20dH {hi20} ({(r['px']/hi20-1)*100:+.2f}%) | 20dL {lo20} ({(r['px']/lo20-1)*100:+.2f}%) | 52wH {r['hi52']} 52wL {r['lo52']} ({r['frm_hi']}%)")
    # last 5 bars vol vs 30d
    v30 = sum(x['v'] for x in b[-31:-1])/30
    print(f"   last5 volx: {[round(x['v']/v30,2) for x in b[-5:]]}")
    print()
