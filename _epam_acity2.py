import json, urllib.request, datetime, math, statistics
UA={"User-Agent":"Mozilla/5.0"}
def chart(t,rng="10y"):
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range={rng}&interval=1d"
    p=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read())
    res=p["chart"]["result"][0]; q=res["indicators"]["quote"][0]
    return [(datetime.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d"),q["open"][i],q["high"][i],q["low"][i],q["close"][i],q["volume"][i] or 0) for i,ts in enumerate(res["timestamp"]) if None not in (q["open"][i],q["high"][i],q["low"][i],q["close"][i])]
def corr(a,b):
    ma,mb=statistics.mean(a),statistics.mean(b)
    num=sum((x-ma)*(y-mb) for x,y in zip(a,b)); da=math.sqrt(sum((x-ma)**2 for x in a)); db=math.sqrt(sum((y-mb)**2 for y in b))
    return num/(da*db) if da and db else 0
S={t:chart(t) for t in ["EPAM","SPY","EXR","CHD","HAYW","POOL","CAH","ENR","RYAN","LLY","SIGI"]}
# today's condition
ep=S["EPAM"]; c=[x[4] for x in ep]
r9=sum(1 for k in range(1,10) if c[-k]<c[-k-1])
print("EPAM last10 downs",r9,"close",c[-1],"low20",min(c[-21:-1]),"<=?",c[-1]<=min(c[-21:-1]))
hi,lo=ep[-1][2],ep[-1][3]; print("close loc %.1f%%"%((c[-1]-lo)/(hi-lo)*100), "vol",ep[-1][5],"avg20",statistics.mean(x[5] for x in ep[-21:-1]))
# EPAM cond dates
def dates_cond(b,floor=0.40):
    c=[x[4] for x in b]; n=len(c); out=[]
    for i in range(20,n):
        if all(c[i-k]<c[i-k-1] for k in range(9)) and c[i]<=min(c[i-20:i]) and (c[i]-b[i][3])/(b[i][2]-b[i][3] if b[i][2]>b[i][3] else 1)<floor:
            out.append(i)
    return out
d5=[b[0] for b in ep]
idx=dates_cond(ep)
print("EPAM down9&low20&lowloc dates:",[ep[i][0] for i in idx])
# broader: down5, low10, low loc
def dates_b(b):
    c=[x[4] for x in b]; n=len(c); out=[]
    for i in range(10,n):
        if all(c[i-k]<c[i-k-1] for k in range(5)) and c[i]<=min(c[i-9:i]):
            out.append(i)
    return out
idxb=dates_b(ep)
print("\nbroader (5 down closes to 10d low): hits",len(idxb))
for h in (5,10,20):
    u=[c[i+h]/c[i]-1 for i in range(len(c)-h)]
    s=[c[i+h]/c[i]-1 for i in idxb if i+h<len(c)]
    cl=[];last=-99
    for i in idxb:
        if i-last>10 and i+h<len(c): cl.append(c[i+h]/c[i]-1); last=i
    print(f"{h}d: n={len(s)} mean={statistics.mean(s)*100:+.2f}% hit={sum(1 for x in s if x>0)/len(s)*100:.0f}% sd={statistics.stdev(s)*100:.1f} t={statistics.mean(s)/(statistics.stdev(s)/math.sqrt(len(s))):+.2f} | clus n={len(cl)} mean={statistics.mean(cl)*100:+.2f}% | uncond mean={statistics.mean(u)*100:+.2f}% hit={sum(1 for x in u if x>0)/len(u)*100:.1f}%")
# 10-session corr to SPY from 6mo bars via daily returns last 11
def rets(b,k=11):
    c=[x[4] for x in b]; return [c[-i]/c[-i-1]-1 for i in range(k,1,-1)]
spy=rets(S["SPY"])
print("\n10-session corr to SPY:")
for t in S:
    print(f"  {t}: {corr(rets(S[t]),spy):+.2f}")
print("EPAM~EXR %.2f  EPAM~CHD %.2f  EPAM~HAYW %.2f"%(corr(rets(S['EPAM']),rets(S['EXR'])),corr(rets(S['EPAM']),rets(S['CHD'])),corr(rets(S['EPAM']),rets(S['HAYW']))))
# vols realized 20d
for t in ["EPAM","EXR","CHD","HAYW","POOL","CAH","ENR","RYAN","LLY","SIGI","SPY"]:
    r=rets(S[t],21); print(f"  {t} sd20={statistics.stdev(r)*100*math.sqrt(252):.1f}%")
