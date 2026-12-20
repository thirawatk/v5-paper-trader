"""Panel data pull for the 2026-11-18 FULL review.

Pulls daily OHLCV and computes Wilder RSI(14), ATR(14), SMA20/50/100,
MACD hist, volume ratio and 3M high/low for the actionable names + SPY.

Data source: tvDatafeed primary (US equities), Yahoo v8 chart fallback.
"""
import json
import sys
import urllib.request

import numpy as np
import pandas as pd

TICKERS = {
    "ZS": ["NYSE", "NASDAQ"],
    "AMZN": ["NASDAQ"],
    "GEV": ["NYSE", "NASDAQ"],
    "MKSI": ["NASDAQ"],
    "OPEN": ["NASDAQ", "NYSE"],
    "SPY": ["AMEX", "NYSE"],
}


def tv_history(ticker, exchanges, n_bars=160):
    """Daily bars from tvDatafeed, trying each exchange in order."""
    try:
        from tvDatafeed import TvDatafeed, Interval
    except Exception as exc:  # noqa: BLE001
        print(f"# tvDatafeed import failed: {exc}", file=sys.stderr)
        return None
    tv = TvDatafeed()
    for exchange in exchanges:
        try:
            bars = tv.get_hist(symbol=ticker, exchange=exchange,
                               interval=Interval.in_daily, n_bars=n_bars)
            if bars is not None and len(bars) > 30:
                return bars.rename(columns={c: c.lower() for c in bars.columns})
        except Exception as exc:  # noqa: BLE001
            print(f"# tv {ticker}/{exchange} failed: {exc}", file=sys.stderr)
    return None


def yahoo_history(ticker, n_days=240):
    """Daily bars from the Yahoo v8 chart endpoint."""
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           f"?range={n_days}d&interval=1d")
    request = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"})
    with urllib.request.urlopen(request, timeout=15) as response:
        payload = json.loads(response.read())
    result = payload["chart"]["result"][0]
    quotes = result["indicators"]["quote"][0]
    dates = (pd.to_datetime(result["timestamp"], unit="s")
             .tz_localize("UTC").tz_convert("America/New_York").date)
    bars = pd.DataFrame({
        "open": quotes["open"], "high": quotes["high"], "low": quotes["low"],
        "close": quotes["close"], "volume": quotes["volume"],
    }, index=dates)
    return bars.dropna(subset=["close"])


def wilder_rsi(close, period=14):
    """Wilder-smoothed RSI, matching the standard definition."""
    delta = close.diff()
    gains = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False).mean()
    losses = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False).mean()
    relative_strength = gains / losses.replace(0, np.nan)
    return 100 - 100 / (1 + relative_strength)


def average_true_range(bars, period=14):
    """Wilder-smoothed ATR."""
    previous_close = bars["close"].shift(1)
    true_range = pd.concat([
        bars["high"] - bars["low"],
        (bars["high"] - previous_close).abs(),
        (bars["low"] - previous_close).abs(),
    ], axis=1).max(axis=1)
    return true_range.ewm(alpha=1 / period, adjust=False).mean()


def macd_histogram(close):
    """MACD histogram (12, 26, 9)."""
    macd = (close.ewm(span=12, adjust=False).mean()
            - close.ewm(span=26, adjust=False).mean())
    return macd - macd.ewm(span=9, adjust=False).mean()


def summarize(ticker, bars):
    """Compact metric row for one ticker."""
    close = bars["close"]
    last = bars.iloc[-1]
    previous = bars.iloc[-2]
    average_volume_20d = bars["volume"].iloc[-21:-1].mean()
    last_quarter = bars.tail(63)
    atr = average_true_range(bars)
    return {
        "ticker": ticker,
        "date": str(bars.index[-1]),
        "open": round(float(last["open"]), 2),
        "high": round(float(last["high"]), 2),
        "low": round(float(last["low"]), 2),
        "close": round(float(last["close"]), 2),
        "prev_close": round(float(previous["close"]), 2),
        "chg_pct": round(float(last["close"] / previous["close"] - 1) * 100, 2),
        "volume": int(last["volume"]),
        "vol_ratio": round(float(last["volume"] / average_volume_20d), 2),
        "sma20": round(float(close.tail(20).mean()), 2),
        "sma50": round(float(close.tail(50).mean()), 2),
        "sma100": round(float(close.tail(100).mean()), 2),
        "atr14": round(float(atr.iloc[-1]), 2),
        "atr_pct": round(float(atr.iloc[-1] / last["close"]) * 100, 2),
        "wilder_rsi14": round(float(wilder_rsi(close).iloc[-1]), 1),
        "macd_hist": round(float(macd_histogram(close).iloc[-1]), 2),
        "high_3m": round(float(last_quarter["high"].max()), 2),
        "low_3m": round(float(last_quarter["low"].min()), 2),
        "bars": int(len(bars)),
    }


def fetch_bars(ticker, exchanges):
    """Preferred source first, Yahoo fallback; returns (bars, source)."""
    bars = tv_history(ticker, exchanges)
    if bars is not None:
        return bars, "tv"
    return yahoo_history(ticker), "yahoo"


def main():
    summary = {}
    for ticker, exchanges in TICKERS.items():
        try:
            bars, source = fetch_bars(ticker, exchanges)
            row = summarize(ticker, bars)
            row["src"] = source
            summary[ticker] = row
        except Exception as exc:  # noqa: BLE001
            summary[ticker] = {"error": str(exc)}
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
