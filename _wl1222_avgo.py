import json
bars = json.load(open("_wl1222_bars.json"))
for t in ["AVGO","TXN","GOOG","MTZ","RDDT","VLO"]:
    b = bars[t][-12:]
    print(f"=== {t} last 12d ===")
    prev=None
    for x in b:
        chg = (x['c']/prev-1)*100 if prev else 0
        rng = x['h']-x['l']
        cl = (x['c']-x['l'])/rng*100 if rng>0 else 50
        print(f"  c={x['c']:8.2f} chg={chg:+6.2f}% H={x['h']:8.2f} L={x['l']:8.2f} cLoc={cl:5.1f} v={x['v']/1e6:7.2f}M")
        prev=x['c']
