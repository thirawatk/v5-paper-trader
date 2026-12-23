import json
bars = json.load(open("_wl1222_bars.json"))
c = json.load(open("_wl1222_calc.json"))
d = {r["t"]: r for r in c}

# For the trend-gate names + near misses, compute trigger-based geometry
# Wyckoff: buy-stop above trigger candle high, stop below trigger candle low
for t in ["AVGO","TXN","VLO","ITRN","MTZ","GOOG","RDDT"]:
    b = bars[t]; r = d[t]; atr = r["atr"]
    last = b[-1]
    trig = last["h"]
    stop = last["l"]
    entry = trig + 0.01
    risk = entry - stop
    if risk <= 0: continue
    # targets: next HVN proxy = 20d high / prior swing high / 52w structure
    hi20 = r["hi20"]
    print(f"{t}: last H {trig} L {stop} | entry {entry} stop {stop} risk {risk:.2f} ({risk/atr:.2f} ATR)")
    for name, tp in [("20dH", hi20), ("+2R", entry+2*risk), ("+1R", entry+risk)]:
        if tp > entry:
            R = (tp-entry)/risk
            pbe = 1/(1+R) if R>0 else 1
            print(f"    TP {name:5} {tp:8.2f}  R={R:.2f}  p_be={pbe*100:.1f}%")
    # price distance to trigger
    print(f"    dist to trigger: {(trig/r['px']-1)*100:+.2f}%")
    print()

# Sizing under 4% cap $293 and 1% risk unit $107 (cron brief) vs $73.27 (desk)
CAP=293.07; RISK_UNIT=107.0
print("=== sizing ===")
for t in ["AVGO","TXN","VLO","ITRN","MTZ","GOOG","RDDT","FBK","ZBH","CLX"]:
    r=d[t]; atr=r["atr"]
    px=r["px"]
    sh_cap = int(CAP//px)
    print(f"{t}: px {px} cap-shares {sh_cap} notional {sh_cap*px:.0f} | 1sh risk at 2ATR {2*atr:.2f}")
