import json, math

bars = json.load(open("_wl1222_bars.json"))
tv = json.load(open("_wl1222.json"))

def wilder_rsi(closes, n=14):
    if len(closes) < n+2: return None
    gains=[]; losses=[]
    for i in range(1,len(closes)):
        d = closes[i]-closes[i-1]
        gains.append(max(d,0.0)); losses.append(max(-d,0.0))
    ag = sum(gains[:n])/n; al = sum(losses[:n])/n
    for i in range(n,len(gains)):
        ag = (ag*(n-1)+gains[i])/n
        al = (al*(n-1)+losses[i])/n
    if al == 0: return 100.0
    rs = ag/al
    return 100 - 100/(1+rs)

def wilder_atr(bars, n=14):
    trs=[]
    for i in range(1,len(bars)):
        h,l,pc = bars[i]["h"], bars[i]["l"], bars[i-1]["c"]
        trs.append(max(h-l, abs(h-pc), abs(l-pc)))
    if len(trs) < n: return None
    atr = sum(trs[:n])/n
    for i in range(n,len(trs)):
        atr = (atr*(n-1)+trs[i])/n
    return atr

rows=[]
for t, b in bars.items():
    if len(b) < 60: continue
    closes=[x["c"] for x in b]
    px = closes[-1]
    rsi = wilder_rsi(closes); atr = wilder_atr(b)
    wins = b[-20:]
    hi20 = max(x["h"] for x in wins); lo20 = min(x["l"] for x in wins)
    hi52 = max(x["h"] for x in b); lo52 = min(x["l"] for x in b)
    vols = [x["v"] for x in b[-31:-1]]
    avgvol = sum(vols)/len(vols) if vols else 0
    last = b[-1]
    rng = last["h"]-last["l"]
    closeLoc = ((last["c"]-last["l"])/rng*100) if rng>0 else 50.0
    volx = last["v"]/avgvol if avgvol else 0
    sma20 = sum(closes[-20:])/20; sma50 = sum(closes[-50:])/50
    sma100 = sum(closes[-100:])/100 if len(closes)>=100 else None
    sma200 = sum(closes[-200:])/200 if len(closes)>=200 else None
    d = tv.get(t, {})
    rows.append(dict(t=t, px=round(px,2), rsi=round(rsi,1) if rsi else None,
        atr=round(atr,2) if atr else None, atr_pct=round(atr/px*100,2) if atr else None,
        closeLoc=round(closeLoc,1), volx=round(volx,2),
        hi20=round(hi20,2), lo20=round(lo20,2), hi52=round(hi52,2), lo52=round(lo52,2),
        sma20=round(sma20,2), sma50=round(sma50,2),
        sma100=round(sma100,2) if sma100 else None,
        sma200=round(sma200,2) if sma200 else None,
        chg=round((px/closes[-2]-1)*100,2),
        frm_hi=round((px/hi52-1)*100,1)))

rows.sort(key=lambda r: -(r["rsi"] or 99))
print(f"{'TKR':6} {'PX':>8} {'CHG%':>6} {'RSI':>6} {'ATR':>6} {'ATR%':>5} {'cLoc':>6} {'volx':>5} {'SMA20':>8} {'SMA50':>8} {'SMA100':>8} {'SMA200':>8} {'frm52h':>7}")
for r in rows:
    print(f"{r['t']:6} {r['px']:8.2f} {r['chg']:6.2f} {r['rsi']:6.1f} {r['atr']:6.2f} {r['atr_pct']:5.1f} {r['closeLoc']:6.1f} {r['volx']:5.2f} {r['sma20']:8.2f} {r['sma50']:8.2f} {r['sma100'] or 0:8.2f} {r['sma200'] or 0:8.2f} {r['frm_hi']:7.1f}")
json.dump(rows, open("_wl1222_calc.json","w"), indent=1)

# Gate test: genuine entry requires price > SMA20 > SMA50 > SMA200 and RSI >= 45 (uptrend dip) OR other
print("\n=== GATE TEST (uptrend: px>SMA20>SMA50>SMA200) ===")
live=[]
for r in rows:
    s200 = r["sma200"] or 0
    if r["px"] > r["sma20"] and r["sma20"] > r["sma50"] and r["px"] > s200 and r["rsi"] >= 45:
        live.append(r); print(f"PASS {r['t']} px {r['px']} > sma20 {r['sma20']} > sma50 {r['sma50']} > sma200 {s200} | rsi {r['rsi']}")
print("live count:", len(live))
