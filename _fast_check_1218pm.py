"""Verified daily-indicator snapshot for Entry Monitor FAST-mode decisions."""

import pandas as pd
import yfinance as yf

TICKERS = ["FBK", "GOOG", "NVDA", "MRVL", "GEV", "CRWV", "AVGO", "SPY"]


def wilder_average(series, period=14):
    return series.ewm(alpha=1 / period, adjust=False).mean()


def true_range(high, low, close):
    prev_close = close.shift(1)
    return pd.concat(
        [high - low, (high - prev_close).abs(), (low - prev_close).abs()], axis=1
    ).max(axis=1)


def atr(high, low, close, period=14):
    return wilder_average(true_range(high, low, close), period)


def rsi(close, period=14):
    delta = close.diff()
    gain = wilder_average(delta.clip(lower=0), period)
    loss = wilder_average((-delta).clip(lower=0), period)
    return 100 - 100 / (1 + gain / loss)


def summarize(ticker):
    bars = yf.Ticker(ticker).history(period="6mo", interval="1d", auto_adjust=False)
    if bars.empty:
        return f"{ticker}: no data"
    close = bars["Close"]
    atr_series = atr(bars["High"], bars["Low"], close)
    rsi_series = rsi(close)
    last_close = close.iloc[-1]
    last_atr = atr_series.iloc[-1]
    return (
        f"{ticker:5s} last={last_close:8.2f} rsiW={rsi_series.iloc[-1]:5.1f} "
        f"atr={last_atr:8.2f} atr%={100 * last_atr / last_close:5.2f} "
        f"sma20={close.rolling(20).mean().iloc[-1]:8.2f} "
        f"sma50={close.rolling(50).mean().iloc[-1]:8.2f}"
    )


for name in TICKERS:
    print(summarize(name))
