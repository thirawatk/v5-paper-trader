#!/usr/bin/env python3
"""Pull fresh daily OHLCV for the actionable names plus the regime gate.

Emits Wilder RSI14, ATR14, SMA20/50/100, close location in range, and volume
ratio so the expert panel can recompute R multiples from real bars.
"""
import datetime
import json
import urllib.request

YAHOO_CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=3mo&interval=1d"
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64)"
TICKERS = ["OPEN", "ACMR", "CRWV", "SPY", "AMZN", "GEV"]


def fetch_chart(ticker):
    request = urllib.request.Request(
        YAHOO_CHART_URL.format(ticker=ticker), headers={"User-Agent": USER_AGENT}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read())


def extract_bars(payload):
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    bars = []
    for i, stamp in enumerate(result["timestamp"]):
        open_, high, low, close = quote["open"][i], quote["high"][i], quote["low"][i], quote["close"][i]
        if None in (open_, high, low, close):
            continue
        bars.append({
            "date": datetime.datetime.utcfromtimestamp(stamp).strftime("%Y-%m-%d"),
            "open": round(open_, 4),
            "high": round(high, 4),
            "low": round(low, 4),
            "close": round(close, 4),
            "volume": quote["volume"][i] or 0,
        })
    return bars


def wilder_rsi(closes, period=14):
    """Wilder-smoothed RSI. Returns None when there is not enough history."""
    if len(closes) < period + 1:
        return None
    gains, losses = [], []
    for previous, current in zip(closes, closes[1:]):
        delta = current - previous
        gains.append(max(delta, 0.0))
        losses.append(max(-delta, 0.0))
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for gain, loss in zip(gains[period:], losses[period:]):
        avg_gain = (avg_gain * (period - 1) + gain) / period
        avg_loss = (avg_loss * (period - 1) + loss) / period
    if avg_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def wilder_atr(bars, period=14):
    """Wilder-smoothed ATR. Returns None when there is not enough history."""
    if len(bars) < period + 1:
        return None
    true_ranges = []
    for previous, current in zip(bars, bars[1:]):
        candidates = (current["high"] - current["low"],
                      abs(current["high"] - previous["close"]),
                      abs(current["low"] - previous["close"]))
        true_ranges.append(max(candidates))
    atr = sum(true_ranges[:period]) / period
    for value in true_ranges[period:]:
        atr = (atr * (period - 1) + value) / period
    return atr


def volume_ratio(bars, window=20):
    trailing = [bar["volume"] for bar in bars[-window - 1:-1]]
    if not trailing:
        return None
    average = sum(trailing) / len(trailing)
    return bars[-1]["volume"] / average if average else None


def close_location_pct(bar):
    span = bar["high"] - bar["low"]
    return (bar["close"] - bar["low"]) / span * 100 if span > 0 else 0.0


def sma(closes, window):
    return round(sum(closes[-window:]) / window, 2) if len(closes) >= window else None


def maybe_round(value, digits=2):
    """Round a value that may be None — keeps summaries JSON-clean."""
    return None if value is None else round(value, digits)


def summarize(ticker, bars):
    closes = [bar["close"] for bar in bars]
    last = bars[-1]
    atr = wilder_atr(bars)
    rsi = wilder_rsi(closes)
    ratio = volume_ratio(bars)
    return {
        "ticker": ticker,
        "last_date": last["date"],
        "last": last,
        "prev_close": bars[-2]["close"],
        "chg_pct": maybe_round((last["close"] / bars[-2]["close"] - 1) * 100),
        "close_loc_pct": maybe_round(close_location_pct(last), 1),
        "vol_ratio": maybe_round(ratio),
        "atr14": maybe_round(atr, 4),
        "atr_pct": maybe_round(atr / last["close"] * 100 if atr else None),
        "rsi_wilder": maybe_round(rsi),
        "sma20": sma(closes, 20),
        "sma50": sma(closes, 50),
        "sma100": sma(closes, 100),
        "high20": round(max(bar["high"] for bar in bars[-20:]), 4),
        "low20": round(min(bar["low"] for bar in bars[-20:]), 4),
        "high60": round(max(bar["high"] for bar in bars[-60:]), 4),
        "low60": round(min(bar["low"] for bar in bars[-60:]), 4),
        "bars_last12": bars[-12:],
    }


def main():
    report = {}
    for ticker in TICKERS:
        try:
            report[ticker] = summarize(ticker, extract_bars(fetch_chart(ticker)))
        except Exception as error:
            report[ticker] = {"ticker": ticker, "error": str(error)}
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
