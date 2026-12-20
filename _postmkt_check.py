import yfinance as yf
import pandas as pd

for t in ["AMZN", "ZS", "MRVL"]:
    try:
        df = yf.download(t, period="12d", interval="1d", progress=False, auto_adjust=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        print("====", t)
        print(df[["Open", "High", "Low", "Close", "Volume"]].tail(7).round(2).to_string())
        c = df["Close"].dropna()
        print("last close:", round(float(c.iloc[-1]), 2), "prev close:", round(float(c.iloc[-2]), 2))
    except Exception as e:
        print(t, "ERR", e)
