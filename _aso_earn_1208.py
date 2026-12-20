import yfinance as yf, pandas as pd, json
h = yf.Ticker('ASO')
cal = h.calendar
print('calendar keys:', {k: str(v) for k, v in cal.items()})
try:
    ed = h.get_earnings_dates(limit=8)
    print(ed.to_string())
except Exception as e:
    print('earnings_dates fail', e)
try:
    print('quarterly income tail:')
    print(h.quarterly_income_stmt.T[['Total Revenue','Net Income']].tail(4).to_string())
except Exception as e:
    print('income fail', e)
try:
    print('earnings history:')
    print(h.earnings_history.to_string() if h.earnings_history is not None else 'none')
except Exception as e:
    print('eh fail', e)
