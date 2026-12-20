import json, urllib.request, datetime, math, statistics
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64)"}
def chart(t,rng="10y"):
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range={rng}&interval=1d"
    r=urllib.request.Request(u,headers=UA)
    p=json.loads(urllib.request.urlopen(r,timeout=30).read())
    res=p["chart"]["result"][0]; q=res["indicators"]["quote"][0]
    out=[]
    for i,ts in enumerate(res["timestamp"]):
        o,h,l,c=q["open"][i],q["high"][i],q["low"][i],q["close"][i]
        if None in (o,h,l,c): continue
        out.append((datetime.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d"),o,h,l,c,q["volume"][i] or 0))
    return out
def study(t):
    b=chart(t)
    c=[x[4] for x in b]; hi=[x[2] for x in b]; lo=[x[3] for x in b]; n=len(c)
    fwd={h:[ (c[i+h]/c[i]-1) if i+h<n else None for i in range(n)] for h in (5,10,20)}
    down=[False]*n
    for i in range(9,n): down[i]=all(c[i-k]<c[i-k-1] for k in range(9))
    low20=[False]*n
    for i in range(20,n): low20[i]=c[i]<=min(c[i-20:i])
    loc=[(c[i]-lo[i])/(hi[i]-lo[i]) if hi[i]>lo[i] else .5 for i in range(n)]
    cond=[down[i] and low20[i] and i<n-20 for i in range(n)]
    idx=[i for i in range(n) if cond[i]]
    print(f"\n=== {t} bars={n} first={b[0][0]} last={b[-1][0]}  hits={len(idx)} (down9={sum(down)} low20={sum(low20)})")
    # clustered (>=10 sessions apart)
    cl=[]; last=-99
    for i in idx:
        if i-last>10: cl.append(i); last=i
    for h in (5,10,20):
        u=[x for x in fwd[h] if x is not None]
        s=[fwd[h][i] for i in idx if fwd[h][i] is not None]
        sc=[fwd[h][i] for i in cl if fwd[h][i] is not None]
        if not s: print(f"{h}d: no samples"); continue
        hit=sum(1 for x in s if x>0)/len(s)*100
        print(f"{h}d: cond n={len(s)} mean={statistics.mean(s)*100:+.2f}% med={statistics.median(s)*100:+.2f}% hit={hit:.0f}% sd={statistics.stdev(s)*100 if len(s)>1 else 0:.1f} | cluster n={len(sc)} mean={statistics.mean(sc)*100:+.2f}% | uncond n={len(u)} mean={statistics.mean(u)*100:+.2f}% hit={sum(1 for x in u if x>0)/len(u)*100:.1f}%")
    for h in (5,10,20):
        s=[fwd[h][i] for i in idx if fwd[h][i] is not None]
        if len(s)>1:
            tstat=statistics.mean(s)/(statistics.stdev(s)/math.sqrt(len(s)))
            print(f"  {h}d t-stat={tstat:+.2f}")
    # era split 10d & 20d
    for a,z in [("2015","2019"),("2020","2022"),("2023","2026")]:
        row=[]
        for h in (10,20):
            s=[fwd[h][idx[j]] for j in range(len(idx)) if fwd[h][idx[j]] is not None and a<=b[idx[j]][0]<=z+"-12-31"]
            row.append(f"{h}d n={len(s)} mean={statistics.mean(s)*100:+.2f}% hit={sum(1 for x in s if x>0)/len(s)*100:.0f}%" if s else f"{h}d n=0")
        print("  era",a,z," | ".join(row))
    return b
ep=study("EPAM")
for t in ("SPY",): study(t)
print("\nEPAM cond dates last 8:", [ep[i][0] for i in []])
