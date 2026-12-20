#!/usr/bin/env python3
"""Build the stage-1 signal board from the three 2-stage monitor runs.

The monitors delete their CSVs after sending, so the signals are recovered from the
latest run output of each job. Prices are re-fetched and the daily series is repaired
from hourly bars (Yahoo's daily endpoint can lag the latest close), then the indicators
the expert pass needs are computed: RSI, ATR, MAs, drawdown, volume ratio, MACD.
"""
import csv
import glob
import json
import os
import re
import urllib.request
from datetime import datetime

import pandas as pd

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
CRON_OUTPUT = "/root/.hermes/profiles/trader/cron/output"
JOBS = {
    "e8ff22b0c078": "S&P 500",
    "32410e12a1d7": "NASDAQ 100",
    "eb660221ba4d": "Russell 2000",
}
SIGNAL_LINE = re.compile(r"Stage 1: ([A-Z.\-]{1,6}) \$([\d.]+)")
OUT_CSV = os.path.join(SCRIPTS, "stage1_signals_{date}.csv")
TABLE_COLUMNS = ["ticker", "universe", "close", "chg_pct", "rsi14", "atr_pct", "sma20",
                 "sma50", "ema200", "dd_pct", "bar_high", "bar_low", "vol_ratio", "macd_hist"]


def latest_output(job_id):
    runs = sorted(glob.glob(os.path.join(CRON_OUTPUT, job_id, "*.md")))
    return runs[-1] if runs else None


def discover_signals():
    """Return {ticker: (universe, signal price, bar date)} from the newest run of each job."""
    signals = {}
    for job_id, universe in JOBS.items():
        path = latest_output(job_id)
        if not path:
            continue
        with open(path) as f:
            text = f.read()
        for ticker, price in SIGNAL_LINE.findall(text):
            signals.setdefault(ticker, (universe, float(price)))
    return signals


def fetch_daily(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=2y&interval=1d"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    payload = json.load(urllib.request.urlopen(request, timeout=30))
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    return pd.DataFrame(
        {
            "open": quote["open"], "high": quote["high"], "low": quote["low"],
            "close": quote["close"], "volume": quote["volume"],
        },
        index=pd.to_datetime(result["timestamp"], unit="s").normalize(),
    ).dropna()


def fetch_last_session(symbol):
    """Rebuild the newest session from hourly bars when the daily series lags."""
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=5d&interval=60m"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    payload = json.load(urllib.request.urlopen(request, timeout=30))
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    frame = pd.DataFrame(
        {
            "open": quote["open"], "high": quote["high"], "low": quote["low"],
            "close": quote["close"], "volume": quote["volume"],
        },
        index=pd.to_datetime(result["timestamp"], unit="s").normalize(),
    ).dropna()
    if frame.empty:
        return None
    day = frame.index.max()
    session = frame[frame.index == day]
    return pd.DataFrame(
        {
            "open": [session.open.iloc[0]], "high": [session.high.max()],
            "low": [session.low.min()], "close": [session.close.iloc[-1]],
            "volume": [session.volume.sum()],
        },
        index=[day],
    )


def load_series(symbol):
    daily = fetch_daily(symbol)
    session = fetch_last_session(symbol)
    if session is not None and (daily.empty or session.index[0] > daily.index.max()):
        daily = pd.concat([daily, session])
    return daily


def rsi_wilder(closes, period=14):
    delta = closes.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False).mean()
    return float(100 - 100 / (1 + gain / loss).iloc[-1])


def average_true_range(frame, period=14):
    high, low, prev_close = frame.high, frame.low, frame.close.shift(1)
    true_range = pd.concat(
        [high - low, (high - prev_close).abs(), (low - prev_close).abs()], axis=1
    ).max(axis=1)
    return float(true_range.rolling(period).mean().iloc[-1])


def macd_state(closes):
    fast = closes.ewm(span=12, adjust=False).mean()
    slow = closes.ewm(span=26, adjust=False).mean()
    macd = fast - slow
    histogram = macd - macd.rolling(9).mean()
    return float(macd.iloc[-1]), float(histogram.iloc[-1])


def describe(symbol, universe, signal_price, frame):
    closes = frame.close
    price = float(closes.iloc[-1])
    high_52 = float(frame.high.tail(252).max())
    atr_value = average_true_range(frame)
    macd_value, histogram_value = macd_state(closes)
    return {
        "ticker": symbol,
        "universe": universe,
        "sig_px": signal_price,
        "close": round(price, 2),
        "chg_pct": round((price / float(closes.iloc[-2]) - 1) * 100, 2),
        "rsi14": round(rsi_wilder(closes), 1),
        "atr14": round(atr_value, 2),
        "atr_pct": round(atr_value / price * 100, 1),
        "sma20": round(float(closes.rolling(20).mean().iloc[-1]), 2),
        "sma50": round(float(closes.rolling(50).mean().iloc[-1]), 2),
        "ema200": round(float(closes.ewm(span=200, adjust=False).mean().iloc[-1]), 2),
        "high_52w": round(high_52, 2),
        "low_52w": round(float(frame.low.tail(252).min()), 2),
        "dd_pct": round((price / high_52 - 1) * 100, 1),
        "bar_high": round(float(frame.high.iloc[-1]), 2),
        "bar_low": round(float(frame.low.iloc[-1]), 2),
        "vol_ratio": round(float(frame.volume.iloc[-1] / frame.volume.tail(20).mean()), 2),
        "macd": round(macd_value, 2),
        "macd_hist": round(histogram_value, 2),
        "bar_date": str(frame.index[-1].date()),
    }


def main():
    signals = discover_signals()
    today = datetime.now().strftime("%Y-%m-%d")
    if not signals:
        print(f"STAGE1 BOARD {today}: no stage-1 signals in the latest monitor runs — no new orders.")
        return

    rows = []
    for symbol, (universe, signal_price) in sorted(signals.items()):
        try:
            rows.append(describe(symbol, universe, signal_price, load_series(symbol)))
        except Exception as error:
            rows.append({"ticker": symbol, "universe": universe, "error": str(error)[:60]})

    board = pd.DataFrame(rows).sort_values("dd_pct")
    out_csv = OUT_CSV.format(date=today)
    board.to_csv(out_csv, index=False, quoting=csv.QUOTE_MINIMAL)
    print(f"STAGE1 BOARD {today} — {len(board)} signals from the 2-stage monitors")
    print(f"CSV: {out_csv}\n")
    print(board[[c for c in TABLE_COLUMNS if c in board.columns]].to_string(index=False))


if __name__ == "__main__":
    main()
