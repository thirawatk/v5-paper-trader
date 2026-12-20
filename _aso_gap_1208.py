import yfinance as yf, pandas as pd
df = yf.Ticker('ASO').history(period='3y', interval='1d', auto_adjust=False).dropna()
# earnings reaction days = known dates from earnings_dates
ed = yf.Ticker('ASO').get_earnings_dates(limit=16)
dates = [d.date() for d in ed.index]
df['gap'] = df.Open / df.Close.shift(1) - 1
df['ret'] = df.Close.pct_change() * 100
rows = []
for d in dates:
    idx = df.index[df.index.date == d]
    if len(idx):
        i = df.index.get_loc(idx[0])
        prev_close = df.Close.iloc[i-1]
        o = df.Open.iloc[i]; c = df.Close.iloc[i]
        # 5d forward from reaction close
        fwd5 = (df.Close.iloc[i+5]/c - 1)*100 if i+5 < len(df) else None
        rows.append(dict(date=str(d), prev=round(prev_close,2), open=round(o,2),
                         gap_pct=round((o/prev_close-1)*100,2), close=round(c,2),
                         day_pct=round((c/prev_close-1)*100,2), fwd5_pct=None if fwd5 is None else round(fwd5,2)))
r = pd.DataFrame(rows)
print(r.to_string(index=False))
print()
print('n =', len(r))
print('gap down (<= -3%): count', (r.gap_pct<=-3).sum(), '| mean day', round(r[r.gap_pct<=-3].day_pct.mean(),2), '| mean fwd5', round(r[r.gap_pct<=-3].fwd5_pct.dropna().mean(),2), '| fwd5 positive', int((r[r.gap_pct<=-3].fwd5_pct>0).sum()), '/', int(r[r.gap_pct<=-3].fwd5_pct.notna().sum()))
print('all: mean day', round(r.day_pct.mean(),2), 'mean fwd5', round(r.fwd5_pct.dropna().mean(),2), 'fwd5>0', int((r.fwd5_pct>0).sum()),'/',int(r.fwd5_pct.notna().sum()))
