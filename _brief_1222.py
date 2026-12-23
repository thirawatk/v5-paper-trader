import json
bars = json.load(open("_wl1222_bars.json"))
c = json.load(open("_wl1222_calc.json"))
d = {r["t"]: r for r in c}
T = ["AVGO","TXN","VLO","ITRN","MTZ","CLX","ZBH","PATK","PNR"]
out={}
for t in T:
    b = bars[t][-10:]
    r = d[t]
    rec = dict(ticker=t, px=r["px"], rsi_w=r["rsi"], atr=r["atr"], atr_pct=r["atr_pct"],
               closeLoc=r["closeLoc"], volx=r["volx"], sma20=r["sma20"], sma50=r["sma50"],
               sma100=r["sma100"], sma200=r["sma200"], hi20=r["hi20"], lo20=r["lo20"],
               hi52=r["hi52"], lo52=r["lo52"], frm_hi=r["frm_hi"],
               bars=[dict(o=round(x["o"],2),h=round(x["h"],2),l=round(x["l"],2),c=round(x["c"],2),v=int(x["v"])) for x in b])
    out[t]=rec
json.dump(out, open("_brief_1222.json","w"), indent=1)
for t in T:
    r=out[t]
    print(t, json.dumps({k:v for k,v in r.items() if k!="bars"}))
