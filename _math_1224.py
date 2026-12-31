#!/usr/bin/env python3
"""Wilder-seeded RSI14/ATR14 on 6 months of daily bars for the 04:30 entry panel."""
import json
import sys
import time

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
sys.path.insert(0, SCRIPTS)

CORE = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
        "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
SLEEVE = ["ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN", "VLO", "AVGO"]
UNIVERSE = CORE + SLEEVE
LOOKBACK_BARS = 130
MIN_SEED_BARS = 60
TV_EXCHANGE_OVERRIDES = {"WTM": "NYSE"}
MATH_FILE = f"{SCRIPTS}/_math_1224.json"
BARS_FILE = f"{SCRIPTS}/_bars_1224.json"


def _to_bar_rows(frame):
    """Normalize a pandas OHLC frame from either data source (tv = lowercase, yahoo = Capitalized).

    Rows with any NaN field (Yahoo emits one for NVDU's first bar) are dropped before
    the Wilder seeding, otherwise RSI comes back NaN.
    """
    frame = frame.dropna(subset=[c for c in frame.columns if c.lower() in
                                 ("open", "high", "low", "close", "volume")])
    columns = {name.lower(): name for name in frame.columns}
    rows = []
    for ts, record in frame.iterrows():
        rows.append({"date": str(ts.date()),
                     "open": float(record[columns["open"]]),
                     "high": float(record[columns["high"]]),
                     "low": float(record[columns["low"]]),
                     "close": float(record[columns["close"]]),
                     "volume": float(record[columns["volume"]])})
    return rows


def _fetch_tv(ticker, client):
    from tvDatafeed import Interval
    exchange = TV_EXCHANGE_OVERRIDES.get(ticker, "NASDAQ")
    try:
        frame = client.get_hist(symbol=ticker, exchange=exchange,
                                interval=Interval.in_daily, n_bars=LOOKBACK_BARS)
    except Exception:
        return None
    return _to_bar_rows(frame) if frame is not None and len(frame) > MIN_SEED_BARS else None


def _fetch_yahoo(ticker):
    try:
        import yfinance as yf
        frame = yf.Ticker(ticker).history(period="6mo", interval="1d")
    except Exception:
        return None
    return _to_bar_rows(frame) if len(frame) > MIN_SEED_BARS else None


def last_market_date():
    """Latest completed US session date, taken from the SPY benchmark series."""
    spy = _fetch_yahoo("SPY")
    return spy[-1]["date"] if spy else None


def load_daily_bars():
    """Yahoo is the source today: TradingView was missing 22 Dec bars for 6 names."""
    latest_session = last_market_date()
    print("last completed US session:", latest_session)

    history, stale = {}, []
    for ticker in UNIVERSE:
        bars = _fetch_yahoo(ticker)
        if bars is None:
            print("NO BARS", ticker)
            continue
        if bars[-1]["date"] != latest_session:
            stale.append(ticker)
        history[ticker] = bars
        time.sleep(0.1)
    if stale:
        print("STALE (last bar != session):", stale)
    return history


def wilder_rsi(closes, period=14):
    if len(closes) < period + 2:
        return None
    gains = [max(closes[i] - closes[i - 1], 0.0) for i in range(1, len(closes))]
    losses = [max(closes[i - 1] - closes[i], 0.0) for i in range(1, len(closes))]
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for gain, loss in zip(gains[period:], losses[period:]):
        avg_gain = (avg_gain * (period - 1) + gain) / period
        avg_loss = (avg_loss * (period - 1) + loss) / period
    if avg_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def wilder_atr(bars, period=14):
    if len(bars) < period + 2:
        return None
    true_ranges = [
        max(bars[i]["high"] - bars[i]["low"],
            abs(bars[i]["high"] - bars[i - 1]["close"]),
            abs(bars[i]["low"] - bars[i - 1]["close"]))
        for i in range(1, len(bars))
    ]
    atr = sum(true_ranges[:period]) / period
    for tr in true_ranges[period:]:
        atr = (atr * (period - 1) + tr) / period
    return atr


def close_location_pct(bar):
    span = bar["high"] - bar["low"]
    return (bar["close"] - bar["low"]) / span * 100 if span > 0 else None


def summarize(ticker, bars):
    closes = [b["close"] for b in bars]
    last, prev = bars[-1], bars[-2]
    rsi = wilder_rsi(closes)
    atr = wilder_atr(bars)
    avg_volume = sum(b["volume"] for b in bars[-20:]) / 20
    return {
        "ticker": ticker,
        "last_date": last["date"],
        "px": round(last["close"], 2),
        "chg_pct": round((last["close"] / prev["close"] - 1) * 100, 2),
        "open": last["open"], "high": last["high"], "low": last["low"],
        "rsi_w": round(rsi, 2) if rsi else None,
        "atr": round(atr, 2) if atr else None,
        "atr_pct": round(atr / last["close"] * 100, 2) if atr else None,
        "close_loc": round(close_location_pct(last), 1),
        "volx": round(last["volume"] / avg_volume, 2) if avg_volume else None,
        "hi20": round(max(b["high"] for b in bars[-20:]), 2),
        "lo20": round(min(b["low"] for b in bars[-20:]), 2),
        "sma20": round(sum(closes[-20:]) / 20, 2),
        "sma50": round(sum(closes[-50:]) / 50, 2) if len(closes) >= 50 else None,
        "sma100": round(sum(closes[-100:]) / 100, 2) if len(closes) >= 100 else None,
    }


def main():
    history = load_daily_bars()
    rows = [summarize(t, history[t]) for t in UNIVERSE if t in history]
    json.dump(rows, open(MATH_FILE, "w"), indent=1)
    json.dump(history, open(BARS_FILE, "w"))
    print(f"{'TKR':<6}{'date':<12}{'px':>9}{'chg%':>7}{'RSIw':>7}{'ATR':>8}{'ATR%':>6}"
          f"{'cLoc':>7}{'vol':>6}{'hi20':>9}{'lo20':>9}")
    for r in rows:
        print(f"{r['ticker']:<6}{r['last_date']:<12}{r['px']:>9.2f}{r['chg_pct']:>7.2f}"
              f"{r['rsi_w']:>7.1f}{r['atr']:>8.2f}{r['atr_pct']:>6.2f}{r['close_loc']:>7.1f}"
              f"{r['volx']:>6.2f}{r['hi20']:>9.2f}{r['lo20']:>9.2f}")


if __name__ == "__main__":
    main()
