#!/usr/bin/env python3
"""Authoritative pre-panel data for the 15 Dec 2026 FULL review.

Pulls ~6 months of daily bars from TradingView (tvdatafeed primary), computes
Wilder-seeded RSI(14) and ATR(14) from the FULL history (never a 12-bar window),
plus close location, volume ratio, and 3-month extremes.
"""
import json

OUT = "/root/.hermes/profiles/trader/cache/scratch/prep_1215.json"
LOOKBACK_BARS = 130
TICKERS = ["SPY", "AVGO", "UAL", "OPEN", "ACMR", "CRWV", "GEV", "MRVL",
           "FBK", "NVDA", "NVDU", "BCC", "AMKR", "MKSI", "GOOG", "ZS",
           "XPEL", "LMAT", "NOAH", "DLB", "WTM", "ITRN", "RDDT", "GDDY", "AMZN"]


def wilder_rsi(closes, period=14):
    if len(closes) < period + 2:
        return None
    gains = [max(closes[i] - closes[i - 1], 0.0) for i in range(1, len(closes))]
    losses = [max(closes[i - 1] - closes[i], 0.0) for i in range(1, len(closes))]
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for i in range(period, len(gains)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period
    if avg_loss == 0:
        return 100.0
    return round(100.0 - 100.0 / (1.0 + avg_gain / avg_loss), 2)


def wilder_atr(highs, lows, closes, period=14):
    if len(closes) < period + 2:
        return None
    true_ranges = [max(highs[i] - lows[i], abs(highs[i] - closes[i - 1]),
                       abs(lows[i] - closes[i - 1])) for i in range(1, len(closes))]
    atr = sum(true_ranges[:period]) / period
    for tr in true_ranges[period:]:
        atr = (atr * (period - 1) + tr) / period
    return round(atr, 4)


def sma(values, period):
    return round(sum(values[-period:]) / period, 2) if len(values) >= period else None


def fetch_bars(ticker):
    from tvDatafeed import TvDatafeed, Interval
    tv = TvDatafeed()
    for exchange in ("NASDAQ", "NYSE"):
        df = tv.get_hist(symbol=ticker, exchange=exchange,
                         interval=Interval.in_daily, n_bars=LOOKBACK_BARS)
        if df is not None and len(df) >= 30:
            return df.dropna()
    return None


def summarize(ticker, df):
    closes = [float(x) for x in df["close"].tolist()]
    highs = [float(x) for x in df["high"].tolist()]
    lows = [float(x) for x in df["low"].tolist()]
    vols = [float(x) for x in df["volume"].tolist()]
    last = -1
    rng = highs[last] - lows[last]
    vol_avg20 = sum(vols[-21:-1]) / 20 if len(vols) >= 21 else None
    atr14 = wilder_atr(highs, lows, closes, 14)
    return {
        "date": str(df.index[-1].date()),
        "close": round(closes[last], 2),
        "open": round(float(df["open"].tolist()[last]), 2),
        "high": round(highs[last], 2), "low": round(lows[last], 2),
        "chg_pct": round((closes[last] / closes[-2] - 1) * 100, 2),
        "rsi_w": wilder_rsi(closes, 14), "atr14": atr14,
        "atr_pct": round(atr14 / closes[last] * 100, 2) if atr14 else None,
        "sma10": sma(closes, 10), "sma20": sma(closes, 20),
        "sma50": sma(closes, 50), "sma100": sma(closes, 100),
        "vol_x": round(vols[last] / vol_avg20, 2) if vol_avg20 else None,
        "close_loc": round((closes[last] - lows[last]) / rng * 100, 1) if rng > 0 else None,
        "green_days_5": sum(1 for i in range(-5, 0) if closes[i] > closes[i - 1]),
        "lo3m": round(min(lows[-63:]), 2), "hi3m": round(max(highs[-63:]), 2),
        "bars": len(closes),
        "last5": [{"date": str(df.index[i].date()), "high": round(highs[i], 2),
                   "low": round(lows[i], 2), "close": round(closes[i], 2),
                   "vol_x": round(vols[i] / vol_avg20, 2) if vol_avg20 else None}
                  for i in range(-5, 0)],
    }


def main():
    rows = {}
    for ticker in TICKERS:
        try:
            df = fetch_bars(ticker)
            rows[ticker] = {"error": "no_data"} if df is None else summarize(ticker, df)
        except Exception as exc:
            rows[ticker] = {"error": f"{type(exc).__name__}: {exc}"}

    with open(OUT, "w") as fh:
        json.dump(rows, fh, indent=1)

    print(f"{'TK':6} {'date':10} {'close':>9} {'chg%':>7} {'RSI_W':>7} {'ATR%':>6} "
          f"{'volx':>5} {'cLoc':>6} {'3mLo':>8} {'3mHi':>8}")
    for ticker, row in rows.items():
        if "error" in row:
            print(f"{ticker:6} ERROR {row['error']}")
            continue
        print(f"{ticker:6} {row['date']:10} {row['close']:9.2f} {row['chg_pct']:7.2f} "
              f"{row['rsi_w']:7.2f} {row['atr_pct']:6.2f} {row['vol_x']:5.2f} "
              f"{row['close_loc']:6.1f} {row['lo3m']:8.2f} {row['hi3m']:8.2f}")


if __name__ == "__main__":
    main()
