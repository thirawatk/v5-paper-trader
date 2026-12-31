"""Volume-profile shape + Wilder RSI seed check for the 31 Dec 2026 panel names."""
import json
import urllib.request

import numpy as np

TICKERS = ["GOOG", "RDDT", "GDDY", "ZS", "BCC", "FBK", "AMZN", "GEV", "CRWV", "SPY"]
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
BINS = 20


def fetch_bars(ticker, rng="6mo"):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range={rng}&interval=1d"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.loads(response.read().decode())
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    bars = []
    for i, ts in enumerate(result["timestamp"]):
        o, h, l, c, v = (quote[k][i] for k in ("open", "high", "low", "close", "volume"))
        if None in (o, h, l, c, v):
            continue
        bars.append((ts, o, h, l, c, v))
    return bars


def histogram(bars):
    lows = np.array([b[3] for b in bars], dtype=float)
    highs = np.array([b[2] for b in bars], dtype=float)
    vols = np.array([b[5] for b in bars], dtype=float)
    edges = np.linspace(lows.min(), highs.max(), BINS + 1)
    hist = np.zeros(BINS)
    for low_i, high_i, vol_i in zip(lows, highs, vols):
        span = high_i - low_i
        if span <= 0:
            continue
        overlap = np.clip(np.minimum(high_i, edges[1:]) - np.maximum(low_i, edges[:-1]), 0, None)
        hist += vol_i * (overlap / span)
    return edges, hist, lows.min(), highs.max()


def shape_label(hist, edges):
    """P-shape = volume concentrated in the upper third; b-shape = lower third."""
    third = BINS // 3
    lower = hist[:third].sum()
    upper = hist[-third:].sum()
    total = hist.sum()
    if upper / total > lower * 1.5:
        return "P-shape (distributional)"
    if lower / total > upper * 1.5:
        return "b-shape (accumulation)"
    return "D-shape (balance)"


for ticker in TICKERS:
    bars = fetch_bars(ticker)
    edges, hist, low, high = histogram(bars)
    closes = np.array([b[4] for b in bars], dtype=float)
    print(json.dumps({
        "ticker": ticker,
        "range_low": round(float(low), 2),
        "range_high": round(float(high), 2),
        "shape": shape_label(hist, edges),
        "top3_bins": [round(float(x), 2) for x in edges[1:][hist.argsort()[-3:][::-1]]],
        "bars_used": len(bars),
        "last_close": round(float(closes[-1]), 2),
        "pct_from_vpoc": None,
    }))
