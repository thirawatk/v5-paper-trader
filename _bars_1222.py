#!/usr/bin/env python3
"""Pull 6-month daily OHLCV + Wilder RSI/ATR for the 22 Dec 2026 04:30 ICT panel.

Seeds Wilder RSI/ATR on the full 6-month history (per skill rule: never a 12-bar window),
emits SMA20/50/100, EMA200, 6m/20d extremes, close location, vol ratio, last 12 bars,
and a 10-session return series for pairwise correlation.
"""
import datetime
import json
import urllib.request

YAHOO_CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=6mo&interval=1d"
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64)"
OUT_PATH = "/root/.hermes/profiles/trader/scripts/_bars_1222.json"
TICKERS = [
    # core 18
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
    "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
    # sleeve / stage-1 watchlist
    "ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN", "VLO", "AVGO",
    # benchmark
    "SPY",
]


def fetch_chart(ticker):
    request = urllib.request.Request(
        YAHOO_CHART_URL.format(ticker=ticker), headers={"User-Agent": USER_AGENT}
    )
    with urllib.request.urlopen(request, timeout=25) as response:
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
    if len(closes) < period + 1:
        return None
    gains = [max(c - p, 0.0) for p, c in zip(closes[:-1], closes[1:])]
    losses = [max(p - c, 0.0) for p, c in zip(closes[:-1], closes[1:])]
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for gain, loss in zip(gains[period:], losses[period:]):
        avg_gain = (avg_gain * (period - 1) + gain) / period
        avg_loss = (avg_loss * (period - 1) + loss) / period
    if avg_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def wilder_atr(bars, period=14):
    if len(bars) < period + 1:
        return None
    ranges = []
    for previous, current in zip(bars[:-1], bars[1:]):
        ranges.append(max(
            current["high"] - current["low"],
            abs(current["high"] - previous["close"]),
            abs(current["low"] - previous["close"]),
        ))
    atr = sum(ranges[:period]) / period
    for value in ranges[period:]:
        atr = (atr * (period - 1) + value) / period
    return atr


def ema(closes, window):
    multiplier = 2 / (window + 1)
    value = closes[0]
    for close in closes[1:]:
        value = (close - value) * multiplier + value
    return value


def sma(closes, window):
    return round(sum(closes[-window:]) / window, 2) if len(closes) >= window else None


def session_returns(closes, window=10):
    return [round(closes[i] / closes[i - 1] - 1, 6) for i in range(len(closes) - window, len(closes))]


def summarize(ticker, bars):
    closes = [bar["close"] for bar in bars]
    last = bars[-1]
    atr = wilder_atr(bars)
    rsi = wilder_rsi(closes)
    trailing = [bar["volume"] for bar in bars[-21:-1]]
    vol_avg = sum(trailing) / len(trailing) if trailing else 0
    span = last["high"] - last["low"]
    close_loc = (last["close"] - last["low"]) / span * 100 if span > 0 else 0.0
    return {
        "ticker": ticker,
        "bars_used": len(bars),
        "last_date": last["date"],
        "last": last,
        "prev_close": bars[-2]["close"],
        "chg_pct": round((last["close"] / bars[-2]["close"] - 1) * 100, 2),
        "close_loc_pct": round(close_loc, 1),
        "vol_ratio": round(last["volume"] / vol_avg, 2) if vol_avg else None,
        "atr14": round(atr, 4) if atr else None,
        "atr_pct": round(atr / last["close"] * 100, 2) if atr else None,
        "rsi_wilder": round(rsi, 2) if rsi is not None else None,
        "sma20": sma(closes, 20),
        "sma50": sma(closes, 50),
        "sma100": sma(closes, 100),
        "ema200": round(ema(closes, 200), 2) if len(closes) >= 60 else None,
        "high6m": round(max(bar["high"] for bar in bars), 4),
        "low6m": round(min(bar["low"] for bar in bars), 4),
        "high20": round(max(bar["high"] for bar in bars[-20:]), 4),
        "low20": round(min(bar["low"] for bar in bars[-20:]), 4),
        "bars_last12": bars[-12:],
        "ret10": session_returns(closes, 10),
    }


def main():
    report = {}
    for ticker in TICKERS:
        try:
            report[ticker] = summarize(ticker, extract_bars(fetch_chart(ticker)))
        except Exception as error:
            report[ticker] = {"ticker": ticker, "error": str(error)}
    with open(OUT_PATH, "w") as handle:
        json.dump(report, handle, indent=1)
    print("written", len(report))


if __name__ == "__main__":
    main()
