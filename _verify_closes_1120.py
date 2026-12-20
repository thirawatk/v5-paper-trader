import yfinance as yf, pandas as pd, numpy as np
tick = ["GOOG","RDDT","GDDY","NVDU","ZS","BCC","FBK","AMZN","MRVL","GEV","MKSI","OPEN","ACMR","AMKR","CRWV","WTM","ITRN","NVDA","SPY"]
df = yf.download(tick, period="8mo", interval="1d", auto_adjust=False, progress=False, group_by="ticker", threads=True)
def wilder_rsi(c, n=14):
    d = c.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    au = up.ewm(alpha=1/n, adjust=False).mean(); ad = dn.ewm(alpha=1/n, adjust=False).mean()
    rs = au/ad.replace(0,np.nan); return 100-100/(1+rs)
def atr(h,l,c,n=14):
    tr = pd.concat([h-l,(h-c.shift()).abs(),(l-c.shift()).abs()],axis=1).max(axis=1)
    return tr.ewm(alpha=1/n, adjust=False).mean()
rows=[]
for t in tick:
    try:
        d = df[t].dropna(subset=["Close"])
    except Exception as e:
        print(t,"ERR",e); continue
    c,h,l,v = d["Close"],d["High"],d["Low"],d["Volume"]
    i=-1
    rows.append(dict(t=t, date=str(d.index[i].date()), close=round(float(c.iloc[i]),2),
        chg=round(float(c.iloc[i]/c.iloc[i-1]-1)*100,2),
        rsi=round(float(wilder_rsi(c).iloc[i]),1),
        atr=round(float(atr(h,l,c).iloc[i]),2),
        volx=round(float(v.iloc[i]/v.iloc[-21:-1].mean()),2),
        vol=round(float(v.iloc[i]/1e6),1),
        sma20=round(float(c.rolling(20).mean().iloc[i]),2),
        sma50=round(float(c.rolling(50).mean().iloc[i]),2),
        sma100=round(float(c.rolling(100).mean().iloc[i]),2),
        hi=round(float(h.iloc[i]),2), lo=round(float(l.iloc[i]),2), op=round(float(d["Open"].iloc[i]),2),
        hi3m=round(float(h.iloc[-63:].max()),2), lo3m=round(float(l.iloc[-63:].min()),2)))
out = pd.DataFrame(rows)
pd.set_option("display.width",250); pd.set_option("display.max_rows",40)
print(out.to_string(index=False))
print("\nSPY last 6 closes:", [round(float(x),2) for x in df["SPY"]["Close"].dropna().iloc[-6:]])
print("SPY dates:", [str(x.date()) for x in df["SPY"]["Close"].dropna().iloc[-6:].index])
for t in ["AMZN","ZS","MKSI","OPEN","CRWV","ACMR"]:
    d=df[t]["Close"].dropna()
    print(t,"last6:",[round(float(x),2) for x in d.iloc[-6:]],"dates:",[str(x.date()) for x in d.iloc[-6:].index])
    dv=df[t]["Volume"].dropna(); print("   vols:",[round(float(x)/1e6,2) for x in dv.iloc[-6:]])
