#!/usr/bin/env python3
"""Collect 3-expert brief data for 2026-11-30 daily entry candidates."""
import json, math
import yfinance as yf
import pandas as pd

TICKERS = ["HAS", "HRB", "MDT", "SJM"]
OUT = "/root/.hermes/profiles/trader/scripts/_brief_data_1130.json"


def rsi(series, period=14):
    delta = series.diff()
    gain = delta.clip(lower=0).ewm(alpha=1/period, adjust=False).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1/period, adjust=False).mean()
    rs = gain / loss.replace(0, math.nan)
    return 100 - (100 / (1 + rs))


def atr(df, period=14):
    h, l, c = df["High"], df["Low"], df["Close"]
    pc = c.shift(1)
    tr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1/period, adjust=False).mean()


out = {}
for t in TICKERS:
    try:
        df = yf.download(t, period="1y", interval="1d", progress=False, auto_adjust=True, threads=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna(subset=["Close"])
        c = df["Close"]
        rec = {
            "ticker": t,
            "last_date": str(df.index[-1].date()),
            "close": round(float(c.iloc[-1]), 2),
            "chg_pct_1d": round(float(c.iloc[-1] / c.iloc[-2] - 1) * 100, 2),
            "rsi14": round(float(rsi(c).iloc[-1]), 1),
            "sma20": round(float(c.rolling(20).mean().iloc[-1]), 2),
            "sma50": round(float(c.rolling(50).mean().iloc[-1]), 2),
            "sma100": round(float(c.rolling(100).mean().iloc[-1]), 2),
            "ema200": round(float(c.ewm(span=200, adjust=False).mean().iloc[-1]), 2),
            "atr14": round(float(atr(df).iloc[-1]), 2),
            "high_52w": round(float(df["High"].max()), 2),
            "low_52w": round(float(df["Low"].min()), 2),
            "pct_from_52w_high": round(float(c.iloc[-1] / df["High"].max() - 1) * 100, 1),
            "avgvol20": int(df["Volume"].tail(20).mean()),
            "dollar_vol_m": round(float(c.iloc[-1] * df["Volume"].tail(20).mean()) / 1e6, 1),
        }
        bars = []
        for idx, row in df.tail(10).iterrows():
            bars.append({
                "date": str(idx.date()),
                "o": round(float(row["Open"]), 2),
                "h": round(float(row["High"]), 2),
                "l": round(float(row["Low"]), 2),
                "c": round(float(row["Close"]), 2),
                "v": int(row["Volume"]),
            })
        rec["bars10"] = bars
        # earnings date (best effort)
        try:
            cal = yf.Ticker(t).calendar
            ed = None
            if isinstance(cal, dict):
                ed = cal.get("Earnings Date")
            rec["earnings"] = str(ed) if ed else "unknown"
        except Exception:
            rec["earnings"] = "unknown"
        out[t] = rec
        print(t, "OK", rec["close"], rec["rsi14"], "earn:", rec["earnings"])
    except Exception as e:
        print(t, "FAIL", repr(e))
        out[t] = {"ticker": t, "error": repr(e)}

with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print("wrote", OUT)
