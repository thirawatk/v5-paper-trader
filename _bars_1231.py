"""Spread of recent bars + swing levels for the 31 Dec 2026 panel names."""
import json
import urllib.request

import numpy as np

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
           "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA", "SPY"]
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"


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


def bar_shape(bar):
    _, o, h, l, c, v = bar
    return {
        "close": round(c, 2),
        "chg_pct": None,
        "close_loc": round((c - l) / (h - l) * 100, 1) if h > l else 50.0,
        "high": round(h, 2),
        "low": round(l, 2),
    }


def last_n_shapes(bars, n=4):
    shapes = []
    for i in range(-n, 0):
        shape = bar_shape(bars[i])
        shape["chg_pct"] = round((bars[i][4] / bars[i - 1][4] - 1) * 100, 2)
        shapes.append(shape)
    return shapes


for ticker in TICKERS:
    bars = fetch_bars(ticker)
    closes = np.array([b[4] for b in bars], dtype=float)
    vols = np.array([b[5] for b in bars], dtype=float)
    avg_vol = float(vols[-21:-1].mean())
    last = bars[-1]
    print(json.dumps({
        "ticker": ticker,
        "bars": last_n_shapes(bars),
        "vol_ratios_4": [round(float(vols[i] / avg_vol), 2) for i in range(-4, 0)],
        "swing_low_10": round(float(min(b[3] for b in bars[-10:])), 2),
        "swing_high_10": round(float(max(b[2] for b in bars[-10:])), 2),
        "hi20": round(float(max(b[2] for b in bars[-21:-1])), 2),
        "close": round(float(last[4]), 2),
    }))
