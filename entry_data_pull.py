#!/usr/bin/env python3
"""Pull recent daily bars plus Wilder RSI14/ATR14 for actionable tickers.

Data chain mirrors monitor_entries.py: TradingView primary, Yahoo fallback.
Feeds the 04:30 FULL-mode three-expert review with real OHLC, not monitor
approximations (monitor RSI is a simple average, not Wilder).

Usage: /usr/local/lib/hermes-agent/venv/bin/python3 entry_data_pull.py
"""

import json
import sys

import pandas as pd

TICKERS = ["SPY", "ACMR", "AMZN", "GOOG", "CRWV", "AMKR", "RDDT", "GDDY"]
OHLC_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]
MIN_BARS = 25
BAR_HISTORY = 60
TAIL_BARS = 8
ATR_RSI_PERIOD = 14
VOLUME_LOOKBACK = 20
SMA_SHORT = 20
SMA_LONG = 50


def bars_via_tradingview(ticker: str) -> pd.DataFrame | None:
    """Daily bars from TradingView; tries NASDAQ then NYSE. None on failure."""
    try:
        from tvDatafeed import Interval, TvDatafeed
    except ImportError:
        return None
    try:
        tv = TvDatafeed()
        for exchange in ("NASDAQ", "NYSE"):
            df = tv.get_hist(
                symbol=ticker,
                exchange=exchange,
                interval=Interval.in_daily,
                n_bars=BAR_HISTORY,
            )
            if df is not None and len(df) >= MIN_BARS:
                df = df.reset_index()
                df.columns = [c.capitalize() for c in df.columns]
                return df[OHLC_COLUMNS]
    except Exception:
        return None
    return None


def bars_via_yahoo(ticker: str) -> pd.DataFrame | None:
    """Daily bars from Yahoo history (quote endpoints return 401)."""
    try:
        import yfinance as yf

        df = yf.Ticker(ticker).history(period="4mo", interval="1d", auto_adjust=False)
        if df is None or len(df) < MIN_BARS:
            return None
        df = df.reset_index()
        df.columns = [c.replace("_", " ").title() for c in df.columns]
        if "Date" not in df.columns:
            df = df.rename(columns={df.columns[0]: "Date"})
        return df[[c for c in OHLC_COLUMNS if c in df.columns]]
    except Exception:
        return None


def wilder_rsi(close: pd.Series, period: int = ATR_RSI_PERIOD) -> float:
    """Wilder-smoothed RSI on the latest bar."""
    delta = close.diff()
    avg_gain = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False).mean()
    avg_loss = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False).mean()
    if avg_loss.iloc[-1] == 0:
        return 100.0
    relative_strength = avg_gain.iloc[-1] / avg_loss.iloc[-1]
    return round(100 - 100 / (1 + relative_strength), 1)


def atr(df: pd.DataFrame, period: int = ATR_RSI_PERIOD) -> float:
    """Wilder-smoothed average true range on the latest bar."""
    previous_close = df["Close"].shift()
    true_range = pd.concat(
        [
            df["High"] - df["Low"],
            (df["High"] - previous_close).abs(),
            (df["Low"] - previous_close).abs(),
        ],
        axis=1,
    ).max(axis=1)
    return round(true_range.ewm(alpha=1 / period, adjust=False).mean().iloc[-1], 2)


def volume_profile(df: pd.DataFrame) -> tuple[pd.Series, float]:
    """Return (per-bar volume ratio vs trailing average, latest volume ratio)."""
    average = df["Volume"].iloc[-(VOLUME_LOOKBACK + 1) : -1].mean()
    if not average:
        return pd.Series([None] * len(df), index=df.index), None
    return df["Volume"] / average, round(float(df["Volume"].iloc[-1] / average), 2)


def summarize(ticker: str, df: pd.DataFrame, source: str) -> dict:
    """Single-ticker metrics dict consumed by the expert prompts."""
    close = df["Close"]
    ratios, last_ratio = volume_profile(df)
    last = df.iloc[-1]
    has_long_history = len(close) >= SMA_LONG
    return {
        "ticker": ticker,
        "source": source,
        "last_date": str(last["Date"])[:10],
        "close": round(float(last["Close"]), 2),
        "open": round(float(last["Open"]), 2),
        "high": round(float(last["High"]), 2),
        "low": round(float(last["Low"]), 2),
        "vol_ratio": last_ratio,
        "rsi_wilder": wilder_rsi(close),
        "atr14": atr(df),
        "sma20": round(float(close.rolling(SMA_SHORT).mean().iloc[-1]), 2),
        "sma50": round(float(close.rolling(SMA_LONG).mean().iloc[-1]), 2)
        if has_long_history
        else None,
        "bars": [
            {
                "d": str(row["Date"])[:10],
                "o": round(float(row["Open"]), 2),
                "h": round(float(row["High"]), 2),
                "l": round(float(row["Low"]), 2),
                "c": round(float(row["Close"]), 2),
                "vr": round(float(ratios.loc[idx]), 2)
                if ratios.loc[idx] is not None
                else None,
            }
            for idx, row in df.tail(TAIL_BARS).iterrows()
        ],
    }


def load_bars(ticker: str) -> tuple[pd.DataFrame | None, str]:
    """Try TradingView then Yahoo. Returns (bars, source_name)."""
    df = bars_via_tradingview(ticker)
    if df is not None:
        return df, "TradingView"
    return bars_via_yahoo(ticker), "Yahoo"


def main() -> None:
    payload = {}
    for ticker in TICKERS:
        df, source = load_bars(ticker)
        payload[ticker] = (
            {"error": "no data from TradingView or Yahoo"}
            if df is None
            else summarize(ticker, df, source)
        )
    print(json.dumps(payload, indent=1))


if __name__ == "__main__":
    sys.exit(main())
