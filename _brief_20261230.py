"""Verified Wilder-seeded RSI14/ATR14 + closeLoc + vol ratio for the 30 Dec 2026 panel."""
import json
import urllib.request

import numpy as np

CORE = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
        "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
SLEEVE = ["ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN", "VLO", "AVGO"]
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"


def fetch_bars(ticker, rng="1y"):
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


def wilder_rsi(closes, period=14):
    deltas = np.diff(np.asarray(closes, dtype=float))
    gains = np.where(deltas > 0, deltas, 0.0)
    losses = np.where(deltas < 0, -deltas, 0.0)
    if len(gains) < period:
        return None
    avg_gain = gains[:period].mean()
    avg_loss = losses[:period].mean()
    for i in range(period, len(deltas)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period
    if avg_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def wilder_atr(bars, period=14):
    true_ranges = []
    for i in range(1, len(bars)):
        high, low = bars[i][2], bars[i][3]
        prev_close = bars[i - 1][4]
        true_ranges.append(max(high - low, abs(high - prev_close), abs(low - prev_close)))
    if len(true_ranges) < period:
        return None
    atr = float(np.mean(true_ranges[:period]))
    for i in range(period, len(true_ranges)):
        atr = (atr * (period - 1) + true_ranges[i]) / period
    return atr


def summarize(ticker):
    bars = fetch_bars(ticker)
    if len(bars) < 60:
        raise ValueError(f"{ticker}: only {len(bars)} bars")
    _, o, h, l, c, v = bars[-1]
    closes = [b[4] for b in bars]
    volumes = [b[5] for b in bars]
    atr = wilder_atr(bars)
    prior_highs = [b[2] for b in bars[-21:-1]]
    return {
        "ticker": ticker,
        "date": bars[-1][0],
        "close": round(c, 2),
        "chg_pct": round((c / bars[-2][4] - 1) * 100, 2),
        "rsi_wilder": round(wilder_rsi(closes), 1),
        "atr14": round(atr, 2),
        "atr_pct": round(atr / c * 100, 2),
        "close_loc": round((c - l) / (h - l) * 100, 1) if h > l else 50.0,
        "vol_ratio": round(v / float(np.mean(volumes[-21:-1])), 2),
        "hi20": round(max(prior_highs), 2),
    }


rows = [summarize(t) for t in CORE + SLEEVE + ["SPY"]]
print(json.dumps(rows, indent=1))
