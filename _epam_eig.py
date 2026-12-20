import json,urllib.request,datetime,math,statistics
UA={"User-Agent":"Mozilla/5.0"}
def chart(t):
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1y&interval=1d"
    p=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read())
    q=p["chart"]["result"][0]["indicators"]["quote"][0]
    return [c for c in q["close"] if c is not None]
T=["ENR","EPAM","CHD","POOL","CAH","RYAN","EXR","HAYW","LLY","SIGI","SPY"]
C={t:chart(t) for t in T}
def rets(c,k=11): return [c[i]/c[i-1]-1 for i in range(len(c)-k+1,len(c))]
R={t:rets(C[t]) for t in T}
def corr(a,b):
    ma,mb=statistics.mean(a),statistics.mean(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
M=[[corr(R[a],R[b]) for b in T] for a in T]
print("corr matrix (10 sessions, 1y bars):")
print("     "+" ".join("%6s"%t for t in T))
for i,t in enumerate(T): print("%5s"%t+" ".join("%6.2f"%x for x in M[i]))
# eigen via jacobi
import copy
n=len(T); A=copy.deepcopy(M)
for _ in range(200):
    p,q=0,1; mx=0
    for i in range(n):
        for j in range(i+1,n):
            if abs(A[i][j])>mx: mx=abs(A[i][j]); p,q=i,j
    if mx<1e-9: break
    th=0.5*math.atan2(2*A[p][q],A[q][q]-A[p][p]); c,s=math.cos(th),math.sin(th)
    for k in range(n):
        apk,aqk=A[p][k],A[q][k]; A[p][k]=c*apk-s*aqk; A[q][k]=s*apk+c*aqk
    for k in range(n):
        akp,akq=A[k][p],A[k][q]; A[k][p]=c*akp-s*akq; A[k][q]=s*akp+c*akq
ev=sorted([A[i][i] for i in range(n)],reverse=True)
print("eigenvalues:",[round(x,1) for x in ev])
print("N_eff = (sum)^2/sum(sq) =", round(sum(ev)**2/sum(x*x for x in ev),2), "of", n)
# sub-batch without SPY
print("without SPY:", round((sum(ev[1:])**2/sum(x*x for x in ev[1:])),2))
