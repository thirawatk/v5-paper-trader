import json
c = json.load(open("_wl1222_calc.json"))
d = {r["t"]: r for r in c}

HELD = {"ZS","AMZN"}  # held per monitor (ZS/AMZN context only). Desk POSITIONS={} but rule says never new-entry these.
print("=== SCORECARD: every watchlist name against the entry gate ===")
print(f"{'TKR':6}{'px>SMA20':>10}{'SMA20>SMA50':>12}{'px>SMA200':>10}{'RSI':>6}{'cLoc':>6}{'volx':>6}{'from20dH':>10}{'verdict':>18}")
rows=[]
for r in sorted(c, key=lambda x: -x["px"]):
    a = r["px"] > r["sma20"]
    b = r["sma20"] > r["sma50"]
    e = r["px"] > (r["sma200"] or 0)
    f20 = (r["px"]/r["hi20"]-1)*100
    # Gate: uptrend structure AND above 20d high on volume OR pullback with RSI<45 & closeLoc>60
    uptrend = a and b and e
    breaking = r["px"] >= r["hi20"]*0.995 and r["volx"] >= 1.2 and r["closeLoc"] >= 60
    pullback = (not uptrend) and r["rsi"] <= 45 and r["closeLoc"] >= 60 and r["px"] > (r["sma200"] or 0)
    if r["t"] in HELD:
        v = "HELD-context"
    elif uptrend and breaking:
        v = "SIGNAL-BREAKOUT"
    elif uptrend:
        v = "UPTREND-no-trig"
    elif pullback:
        v = "PULLBACK-cand"
    else:
        v = "-"
    print(f"{r['t']:6}{str(a):>10}{str(b):>12}{str(e):>10}{r['rsi']:6.1f}{r['closeLoc']:6.1f}{r['volx']:6.2f}{f20:10.2f}{v:>18}")
    rows.append((r["t"], v, f20, r["rsi"], r["closeLoc"], r["volx"]))
print()
print("SIGNAL-BREAKOUT:", [x[0] for x in rows if x[1]=="SIGNAL-BREAKOUT"])
print("UPTREND-no-trig:", [x[0] for x in rows if x[1]=="UPTREND-no-trig"])
print("PULLBACK-cand:", [x[0] for x in rows if x[1]=="PULLBACK-cand"])
