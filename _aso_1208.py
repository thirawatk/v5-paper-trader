import yfinance as yf, pandas as pd
pd.set_option('display.width', 200)
t = 'ASO'
h = yf.Ticker(t)
df = h.history(period='6mo', interval='1d', auto_adjust=False).dropna()
print(t, 'bars', len(df))
print(df.tail(12)[['Open','High','Low','Close','Volume']].round(2).to_string())
for n in (20, 50, 100):
    print('SMA%d' % n, round(df.Close.rolling(n).mean().iloc[-1], 2))
print('EMA200', round(df.Close.ewm(span=200, adjust=False).mean().iloc[-1], 2))
tr = pd.concat([df.High-df.Low, (df.High-df.Close.shift()).abs(), (df.Low-df.Close.shift()).abs()], axis=1).max(axis=1)
print('ATR14', round(tr.rolling(14).mean().iloc[-1], 2))
print('52wHigh(close)', round(df.Close.tail(252).max(), 2), '52wLow(close)', round(df.Close.tail(252).min(), 2))
print('Vol20avg', int(df.Volume.tail(20).mean()), 'lastVol', int(df.Volume.iloc[-1]))
cal = h.calendar
print('earnings/calendar', cal)
