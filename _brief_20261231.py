"""Verified Wilder-seeded RSI14/ATR14 + closeLoc + vol ratio for the 31 Dec 2026 panel.

Also emits the measured 10-session correlation vs SPY (computed from overlapping
daily returns, not asserted) and the ~6-month volume profile (VPOC/VAH/VAL).
"""
import json
import urllib.request

import numpy as np

CORE = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
        "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
SLEEVE = ["ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN", "VLO", "AVGO"]
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
PROFILE_LOOKBACK_BARS = 126
PROFILE_BINS = 24
VALUE_AREA_FRACTION = 0.70
CORRELATION_SESSIONS = 10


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


def volume_profile(bars):
    """VPOC/VAH/VAL from the trailing six months, weighted by bar volume."""
    window = bars[-PROFILE_LOOKBACK_BARS:]
    lows = np.array([b[3] for b in window], dtype=float)
    highs = np.array([b[2] for b in window], dtype=float)
    vols = np.array([b[5] for b in window], dtype=float)
    edges = np.linspace(lows.min(), highs.max(), PROFILE_BINS + 1)
    histogram = np.zeros(PROFILE_BINS)
    for low_i, high_i, vol_i in zip(lows, highs, vols):
        span = high_i - low_i
        if span <= 0:
            continue
        overlap = np.clip(np.minimum(high_i, edges[1:]) - np.maximum(low_i, edges[:-1]), 0, None)
        histogram += vol_i * (overlap / span)
    total = histogram.sum()
    if total <= 0:
        return None
    centers = (edges[1:] + edges[:-1]) / 2
    selected, running = [], 0.0
    for index in np.argsort(histogram)[::-1]:
        running += histogram[index]
        selected.append(index)
        if running / total >= VALUE_AREA_FRACTION:
            break
    return {
        "vpoc": round(float(centers[histogram.argmax()]), 2),
        "vah": round(float(centers[max(selected)]), 2),
        "val": round(float(centers[min(selected)]), 2),
        "range_low": round(float(lows.min()), 2),
        "range_high": round(float(highs.max()), 2),
    }


def summarize(ticker):
    bars = fetch_bars(ticker)
    if len(bars) < 60:
        raise ValueError(f"{ticker}: only {len(bars)} bars")
    _, _, high, low, close, volume = bars[-1]
    closes = [b[4] for b in bars]
    volumes = [b[5] for b in bars]
    atr = wilder_atr(bars)
    prior_highs = [b[2] for b in bars[-21:-1]]
    row = {
        "ticker": ticker,
        "close": round(close, 2),
        "chg_pct": round((close / bars[-2][4] - 1) * 100, 2),
        "rsi_wilder": round(wilder_rsi(closes), 1),
        "atr14": round(atr, 2),
        "atr_pct": round(atr / close * 100, 2),
        "close_loc": round((close - low) / (high - low) * 100, 1) if high > low else 50.0,
        "vol_ratio": round(volume / float(np.mean(volumes[-21:-1])), 2),
        "hi20": round(max(prior_highs), 2),
        "sma20": round(float(np.mean(closes[-20:])), 2),
        "sma50": round(float(np.mean(closes[-50:])), 2),
    }
    row.update(volume_profile(bars) or {})
    return row


def correlation_vs_spy(tickers):
    """Pairwise Pearson correlation of overlapping daily returns vs SPY."""
    returns = {}
    for ticker in tickers:
        closes = np.array([b[4] for b in fetch_bars(ticker, rng="3mo")], dtype=float)
        returns[ticker] = (np.diff(closes) / closes[:-1])[-CORRELATION_SESSIONS:]
    spy = returns["SPY"]
    return {
        ticker: round(float(np.corrcoef(series, spy)[0, 1]), 3)
        for ticker, series in returns.items()
        if ticker != "SPY"
    }


rows = [summarize(ticker) for ticker in CORE + SLEEVE + ["SPY"]]
print("=== METRICS ===")
print(json.dumps(rows, indent=1))
corrs = correlation_vs_spy(CORE + SLEEVE + ["SPY"])
print("=== CORR vs SPY (10-session overlapping returns) ===")
print(json.dumps(dict(sorted(corrs.items(), key=lambda kv: -kv[1])), indent=1))
mean_abs_rho = float(np.mean([abs(v) for v in corrs.values()]))
count = len(corrs)
print("mean |rho|:", round(mean_abs_rho, 3),
      "-> N_eff:", round(count / (1 + (count - 1) * mean_abs_rho), 2))
