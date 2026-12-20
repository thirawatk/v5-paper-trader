import yfinance as yf, pandas as pd, numpy as np
for t in ["AMZN","MKSI","OPEN","SPY","ZS"]:
    d = yf.download(t, period="4mo", interval="1d", auto_adjust=False, progress=False)
    if isinstance(d.columns, pd.MultiIndex): d.columns = d.columns.get_level_values(0)
    b = d.tail(7)
    print(f"\n=== {t} (last 7 bars) ===")
    for i,r in b.iterrows():
        print(f"{i.date()} O {r.Open:8.2f} H {r.High:8.2f} L {r.Low:8.2f} C {r.Close:8.2f} V {r.Volume/1e6:7.2f}M  range/ATR {(r.High-r.Low):.2f} close_pos {100*(r.Close-r.Low)/max(r.High-r.Low,0.001):.0f}%")
    c=d.Close; h=d.High; l=d.Low
    tr = pd.concat([h-l,(h-c.shift()).abs(),(l-c.shift()).abs()],axis=1).max(axis=1)
    atr = tr.ewm(alpha=1/14, adjust=False).mean().iloc[-1]
    print(f"ATR14 {atr:.2f} ({100*atr/c.iloc[-1]:.2f}% of price) | 20d avgvol {d.Volume.iloc[-21:-1].mean()/1e6:.2f}M | 3M high {h.iloc[-63:].max():.2f} low {l.iloc[-63:].min():.2f}")
