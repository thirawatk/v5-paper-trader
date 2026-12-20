"""Daily-bar metrics for the monitored watchlist: Wilder RSI, ATR, SMAs, volume ratio.

Yahoo v8 chart is the only Yahoo endpoint that still returns data (v7/quote is 401),
so every metric is derived locally from the daily bars rather than trusted from a
quote feed. Wilder smoothing matches the 3-expert review's RSI convention.
"""
import json
import time
import urllib.request

import numpy as np
import pandas as pd

WATCHLIST = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
             "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
BENCHMARKS = ["SPY"]
CHART_URL = ("https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
             "?range=1y&interval=1d&includePrePost=false")
REQUEST_HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
RSI_PERIOD = 14
ATR_PERIOD = 14
OUTPUT_FILE = "/root/.hermes/profiles/trader/scripts/_fast_bars_1118.json"


def fetch_daily_bars(ticker, attempts=3):
    """Return an OHLCV DataFrame indexed by date, or raise after the last attempt."""
    last_error = None
    for attempt in range(attempts):
        try:
            request = urllib.request.Request(CHART_URL.format(ticker=ticker), headers=REQUEST_HEADERS)
            with urllib.request.urlopen(request, timeout=15) as response:
                payload = json.load(response)
            result = payload["chart"]["result"][0]
            frame = pd.DataFrame({
                "open": result["indicators"]["quote"][0]["open"],
                "high": result["indicators"]["quote"][0]["high"],
                "low": result["indicators"]["quote"][0]["low"],
                "close": result["indicators"]["quote"][0]["close"],
                "volume": result["indicators"]["quote"][0]["volume"],
            }, index=pd.to_datetime(result["timestamp"], unit="s").date)
            return frame.dropna(subset=["close"])
        except Exception as error:  # network, throttle or malformed payload
            last_error = error
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"{ticker}: {last_error}")


def wilder_rsi(closes, period=RSI_PERIOD):
    """Wilder-smoothed RSI of the last bar."""
    delta = closes.diff()
    gain = delta.clip(lower=0.0).ewm(alpha=1 / period, adjust=False).mean()
    loss = (-delta.clip(upper=0.0)).ewm(alpha=1 / period, adjust=False).mean()
    relative_strength = gain.iloc[-1] / loss.iloc[-1] if loss.iloc[-1] else float("inf")
    return 100.0 - 100.0 / (1.0 + relative_strength)


def wilder_atr(frame, period=ATR_PERIOD):
    """Wilder-smoothed ATR of the last bar."""
    previous_close = frame["close"].shift(1)
    true_range = pd.concat([
        frame["high"] - frame["low"],
        (frame["high"] - previous_close).abs(),
        (frame["low"] - previous_close).abs(),
    ], axis=1).max(axis=1)
    return true_range.ewm(alpha=1 / period, adjust=False).mean().iloc[-1]


def volume_ratio(frame, window=20):
    """Last bar's volume against the trailing 20-session average."""
    average = frame["volume"].iloc[-window - 1:-1].mean()
    return frame["volume"].iloc[-1] / average if average else float("nan")


def summarize(ticker, frame):
    closes = frame["close"]
    macd_line = closes.ewm(span=12, adjust=False).mean() - closes.ewm(span=26, adjust=False).mean()
    signal_line = macd_line.ewm(span=9, adjust=False).mean()
    metrics = {
        "close": float(closes.iloc[-1]),
        "change_pct": float(closes.iloc[-1] / closes.iloc[-2] - 1.0) * 100.0,
        "rsi14": float(wilder_rsi(closes)),
        "stoch_k": float((closes.iloc[-1] - frame["low"].iloc[-14:].min())
                         / (frame["low"].iloc[-14:].max() - frame["low"].iloc[-14:].min()) * 100.0),
        "atr14": float(wilder_atr(frame)),
        "vol_ratio": float(volume_ratio(frame)),
        "sma20": float(closes.iloc[-20:].mean()),
        "sma50": float(closes.iloc[-50:].mean()) if len(closes) >= 50 else float("nan"),
        "sma100": float(closes.iloc[-100:].mean()) if len(closes) >= 100 else float("nan"),
        "macd_hist": float(macd_line.iloc[-1] - signal_line.iloc[-1]),
        "high_3m": float(frame["high"].iloc[-63:].max()),
        "low_3m": float(frame["low"].iloc[-63:].min()),
        "last_bar": str(frame.index[-1]),
    }
    return metrics


def main():
    results = {}
    for ticker in WATCHLIST + BENCHMARKS:
        try:
            results[ticker] = summarize(ticker, fetch_daily_bars(ticker))
        except Exception as error:  # one bad symbol must not stop the snapshot
            results[ticker] = {"error": str(error)[:120]}
        time.sleep(0.3)

    print(f"{'TICKER':6s} {'CLOSE':>9s} {'CHG%':>7s} {'RSI':>6s} {'RVOL':>5s} "
          f"{'SMA20':>9s} {'SMA50':>9s} {'SMA100':>9s} {'ATR':>7s} {'MACDh':>7s} {'BAR':>11s}")
    for ticker, metrics in results.items():
        if "error" in metrics:
            print(f"{ticker:6s} ERROR {metrics['error']}")
            continue
        print(f"{ticker:6s} {metrics['close']:9.2f} {metrics['change_pct']:+7.2f} "
              f"{metrics['rsi14']:6.1f} {metrics['vol_ratio']:5.2f} {metrics['sma20']:9.2f} "
              f"{metrics['sma50']:9.2f} {metrics['sma100']:9.2f} {metrics['atr14']:7.2f} "
              f"{metrics['macd_hist']:+7.2f} {metrics['last_bar']:>11s}")

    spy = results.get("SPY", {})
    if "close" in spy:
        gate = "OPEN" if spy["close"] > 732.71 else "CLOSED"
        print(f"\nSPY {spy['close']:.2f} ({spy['change_pct']:+.2f}%) rvol={spy['vol_ratio']:.2f} "
              f"RSI={spy['rsi14']:.1f} SMA20={spy['sma20']:.2f} SMA50={spy['sma50']:.2f} "
              f"3M low={spy['low_3m']:.2f} | gate $732.71: {gate}")

    with open(OUTPUT_FILE, "w") as handle:
        json.dump(results, handle, indent=1)


if __name__ == "__main__":
    main()
