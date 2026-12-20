import yfinance as yf
h = yf.Ticker('ASO')
ed = h.get_earnings_dates(limit=6)
print(ed.to_string())
