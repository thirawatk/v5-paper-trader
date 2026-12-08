import yfinance as yf, pandas as pd, json
out = {}
for t in ("AFG", "RLI"):
    h = yf.Ticker(t).history(period="1y", auto_adjust=False).dropna()
    c = h["Close"]
    df = pd.DataFrame({"o": h["Open"], "h": h["High"], "l": h["Low"], "c": c, "v": h["Volume"]})
    tr = pd.concat([df["h"] - df["l"], (df["h"] - c.shift()).abs(), (df["l"] - c.shift()).abs()], axis=1).max(axis=1)
    atr = float(tr.rolling(14).mean().iloc[-1])
    d = c.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    rs = up.ewm(alpha=1/14, adjust=False).mean() / dn.ewm(alpha=1/14, adjust=False).mean()
    rsi = float((100 - 100/(1 + rs)).iloc[-1])
    p = float(c.iloc[-1])
    try:
        info = yf.Ticker(t).info
        dy = info.get("dividendYield")
        exdiv = info.get("exDividendDate")
    except Exception:
        dy, exdiv = None, None
    out[t] = {
        "price": round(p, 2), "rsi14": round(rsi, 1), "atr14": round(atr, 2),
        "sma20": round(float(c.rolling(20).mean().iloc[-1]), 2),
        "sma50": round(float(c.rolling(50).mean().iloc[-1]), 2),
        "sma100": round(float(c.rolling(100).mean().iloc[-1]), 2),
        "ema200": round(float(c.ewm(span=200, adjust=False).mean().iloc[-1]), 2),
        "hi52": round(float(df["h"].tail(252).max()), 2),
        "lo52": round(float(df["l"].tail(252).min()), 2),
        "avgvol20": int(df["v"].rolling(20).mean().iloc[-1]),
        "vol_x": round(float(df["v"].iloc[-1] / df["v"].rolling(20).mean().iloc[-1]), 2),
        "divyield": dy, "exdiv": exdiv,
        "bars": [{"d": str(i.date()), "o": round(float(r["o"]), 2), "h": round(float(r["h"]), 2),
                  "l": round(float(r["l"]), 2), "c": round(float(r["c"]), 2), "v": int(r["v"])}
                 for i, r in df.tail(12).iterrows()],
    }
print(json.dumps(out, indent=1))
open("/root/.hermes/profiles/trader/cache/scratch/afg_rli.json", "w").write(json.dumps(out))
