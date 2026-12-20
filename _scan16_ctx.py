import yfinance as yf, pandas as pd, json
out = {}
for t in ["ENR","EPAM","CHD","POOL","CAH","RYAN","EXR","HAYW","LLY","SIGI","SPY"]:
    d = yf.Ticker(t).history(period="1y", interval="1d", auto_adjust=False)
    if d.empty:
        out[t] = {"error":"no data"}; continue
    d = d.dropna()
    c = d['Close']; h=d['High']; l=d['Low']; v=d['Volume']
    sma20=c.rolling(20).mean(); sma50=c.rolling(50).mean(); sma100=c.rolling(100).mean(); sma200=c.rolling(200).mean()
    e200=c.ewm(span=200,adjust=False).mean()
    tr = pd.concat([h-l,(h-c.shift()).abs(),(l-c.shift()).abs()],axis=1).max(axis=1)
    atr = tr.rolling(14).mean()
    delta = c.diff()
    up = delta.clip(lower=0).rolling(14).mean(); dn = (-delta.clip(upper=0)).rolling(14).mean()
    rsi = 100 - 100/(1+up/dn)
    hi52 = c.tail(252).max(); lo52 = c.tail(252).min()
    rows=[]
    for i in d.tail(10).index:
        rows.append({"d":str(i.date()),"o":round(float(d.loc[i,'Open']),2),"h":round(float(d.loc[i,'High']),2),
                     "l":round(float(d.loc[i,'Low']),2),"c":round(float(d.loc[i,'Close']),2),"v":int(d.loc[i,'Volume'])})
    out[t] = {
      "last": round(float(c.iloc[-1]),2),
      "chg_pct": round(float(c.iloc[-1]/c.iloc[-2]-1)*100,2),
      "rsi": round(float(rsi.iloc[-1]),1),
      "sma20": round(float(sma20.iloc[-1]),2), "sma50": round(float(sma50.iloc[-1]),2),
      "sma100": round(float(sma100.iloc[-1]),2), "sma200": round(float(sma200.iloc[-1]),2),
      "ema200": round(float(e200.iloc[-1]),2),
      "atr": round(float(atr.iloc[-1]),2),
      "hi52": round(float(hi52),2), "lo52": round(float(lo52),2),
      "dd_from_hi": round(float(c.iloc[-1]/hi52-1)*100,2),
      "avgvol20": int(v.tail(20).mean()),
      "bars": rows,
    }
print(json.dumps(out, indent=1))
