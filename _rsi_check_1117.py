"""Compare simple-average RSI (monitor method) with Wilder RSI on daily closes."""
import json

import pandas as pd
import yfinance as yf


def wilder_rsi(closes: pd.Series, period: int = 14) -> float:
    delta = closes.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False).mean()
    return float(100 - 100 / (1 + gain.iloc[-1] / loss.iloc[-1]))


def simple_rsi(closes: pd.Series, period: int = 14) -> float:
    """Monitor method: average over the last `period` changes only."""
    changes = [float(closes.iloc[i] - closes.iloc[i - 1]) for i in range(len(closes) - period, len(closes))]
    avg_gain = sum(c for c in changes if c > 0) / period
    avg_loss = -sum(c for c in changes if c < 0) / period
    if avg_loss == 0:
        return 100.0
    return 100 - 100 / (1 + avg_gain / avg_loss)


for ticker in ("ZS", "AMZN", "GDDY"):
    frame = yf.download(ticker, period="6mo", interval="1d", progress=False, auto_adjust=False)
    if isinstance(frame.columns, pd.MultiIndex):
        frame.columns = frame.columns.get_level_values(0)
    closes = frame["Close"].dropna()
    print(ticker, "last 15 closes:", [round(float(x), 2) for x in closes.tail(15)])
    print(
        f"  Wilder RSI {wilder_rsi(closes):.1f} | simple-14 RSI {simple_rsi(closes):.1f} "
        f"| 1d {float(closes.iloc[-1] / closes.iloc[-2] - 1) * 100:+.2f}%"
    )
