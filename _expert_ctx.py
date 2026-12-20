import yfinance as yf, pandas as pd, numpy as np, json
tk = ["AMZN", "ZS", "MRVL", "GOOG", "FBK", "MKSI"]
out = {}
for t in tk:
    try:
        d = yf.Ticker(t).history(period="3mo", interval="1d")
        d = d.dropna()
        if d.empty:
            print(t, "EMPTY"); continue
        d.index = d.index.tz_localize(None)
        last = d.iloc[-1]
        h20 = d['High'].iloc[-20:]
        l20 = d['Low'].iloc[-20:]
        atr = (d['High'] - d['Low']).rolling(14).mean().iloc[-1]
        row = {
            "last_date": str(d.index[-1].date()),
            "close": round(float(last['Close']), 2),
            "open": round(float(last['Open']), 2),
            "high": round(float(last['High']), 2),
            "low": round(float(last['Low']), 2),
            "vol": int(last['Volume']),
            "vol_avg20": int(d['Volume'].iloc[-21:-1].mean()),
            "atr14": round(float(atr), 2),
            "low20": round(float(l20.min()), 2),
            "high20": round(float(h20.max()), 2),
            "low10": round(float(d['Low'].iloc[-10:].min()), 2),
            "high10": round(float(d['High'].iloc[-10:].max()), 2),
            "low5": round(float(d['Low'].iloc[-5:].min()), 2),
            "high5": round(float(d['High'].iloc[-5:].max()), 2),
            "bars6": [{"d": str(i.date()), "o": round(float(r.Open), 2), "h": round(float(r.High), 2),
                       "l": round(float(r.Low), 2), "c": round(float(r.Close), 2), "v": int(r.Volume)}
                      for i, r in d.iloc[-6:].iterrows()],
        }
        px = ((d['High'] + d['Low']) / 2).values
        w = d['Volume'].values
        hist, edges = np.histogram(px, bins=24, weights=w)
        i0 = int(hist.argmax())
        row["poc3m"] = round(float((edges[i0] + edges[i0 + 1]) / 2), 2)
        order = np.argsort(hist)[::-1]
        cum = 0.0
        tot = float(hist.sum())
        sel = []
        for i in order:
            sel.append(int(i)); cum += float(hist[i])
            if cum >= 0.7 * tot:
                break
        row["va_low"] = round(float(min(edges[i] for i in sel)), 2)
        row["va_high"] = round(float(max(edges[i + 1] for i in sel)), 2)
        out[t] = row
    except Exception as e:
        print(t, "ERR", e)

print(json.dumps(out, indent=1))
with open("/root/.hermes/profiles/trader/scripts/_expert_ctx.json", "w") as f:
    json.dump(out, f, indent=1)
