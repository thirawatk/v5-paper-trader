import yfinance as yf, pandas as pd, numpy as np
df = yf.Ticker('ASO').history(period='2y', interval='1d', auto_adjust=False).dropna()
df['rsi'] = 100 - 100/(1 + df.Close.diff().clip(lower=0).ewm(alpha=1/14, adjust=False).mean() /
                      (-df.Close.diff().clip(upper=0)).ewm(alpha=1/14, adjust=False).mean())
df['fwd5'] = df.Close.shift(-5)/df.Close - 1
df['fwd10'] = df.Close.shift(-10)/df.Close - 1
df['fwd20'] = df.Close.shift(-20)/df.Close - 1
df['dayret'] = df.Close.pct_change()
sig = df[(df.rsi < 45) & (df.dayret < -0.03)]
print('Signal: RSI<45 AND day<-3%  n =', len(sig))
for h in ('fwd5','fwd10','fwd20'):
    s = sig[h].dropna()
    print(h, 'n', len(s), 'mean %', round(s.mean()*100,2), 'median %', round(s.median()*100,2), 'hit%', round((s>0).mean()*100,1))
print()
for h in ('fwd5','fwd10','fwd20'):
    s = df[h].dropna()
    print('UNCOND', h, 'n', len(s), 'mean %', round(s.mean()*100,2), 'median %', round(s.median()*100,2), 'hit%', round((s>0).mean()*100,1))
print()
print('signal dates:', [str(d.date()) for d in sig.index])
