import yfinance as yf, pandas as pd, numpy as np, json
tickers = ["ZS","AMZN","GDDY","MKSI","SPY","FBK"]
out = {}
for t in tickers:
    df = yf.download(t, period="9mo", interval="1d", progress=False, auto_adjust=False)
    if df is None or len(df) < 60:
        out[t] = {"error": "no data"}
        continue
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.dropna(subset=["Close"])
    c = df["Close"]; h = df["High"]; l = df["Low"]; v = df["Volume"]
    tr = pd.concat([h-l, (h-c.shift()).abs(), (l-c.shift()).abs()], axis=1).max(axis=1)
    atr = tr.rolling(14).mean().iloc[-1]
    delta = c.diff()
    up = delta.clip(lower=0).ewm(alpha=1/14, adjust=False).mean()
    dn = (-delta.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
    rsi = (100 - 100/(1+up/dn)).iloc[-1]
    ema12 = c.ewm(span=12, adjust=False).mean(); ema26 = c.ewm(span=26, adjust=False).mean()
    macd = ema12-ema26; sig = macd.ewm(span=9, adjust=False).mean()
    sma20 = c.rolling(20).mean().iloc[-1]; sma50 = c.rolling(50).mean().iloc[-1]; sma100 = c.rolling(100).mean().iloc[-1]
    bars = []
    for i in range(-8, 0):
        bars.append({"d": str(df.index[i].date()), "O": round(float(df["Open"].iloc[i]),2), "H": round(float(h.iloc[i]),2), "L": round(float(l.iloc[i]),2), "C": round(float(c.iloc[i]),2), "VolM": round(float(v.iloc[i])/1e6,2)})
    out[t] = {"close": round(float(c.iloc[-1]),2), "prev": round(float(c.iloc[-2]),2),
              "pct": round(float(c.iloc[-1]/c.iloc[-2]-1)*100,2), "atr14": round(float(atr),2),
              "rsi14": round(float(rsi),1), "macd_hist": round(float((macd-sig).iloc[-1]),2),
              "sma20": round(float(sma20),2), "sma50": round(float(sma50),2), "sma100": round(float(sma100),2),
              "hi3m": round(float(h.iloc[-63:].max()),2), "lo3m": round(float(l.iloc[-63:].min()),2),
              "vol_ratio": round(float(v.iloc[-1]/v.iloc[-21:-1].mean()),2), "bars": bars}
print(json.dumps(out, indent=1))
