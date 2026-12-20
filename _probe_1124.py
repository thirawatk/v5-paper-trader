#!/usr/bin/env python3
"""Read-only market probe for the 24 Nov 2026 04:30 FULL-mode expert review.

Pulls verified daily bars (TradingView primary, Yahoo fallback) for the SPY gate
benchmark and the actionable watchlist names, then prints the facts the three
experts need: OHLC, volume vs 20-day average, ATR14, Wilder RSI14, SMAs, 3-month
range, close location value. No writes, no orders.
"""
import json
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

WATCHLIST = {
    "SPY": ["AMEX", "NYSE"],
    "AMZN": ["NASDAQ"],
    "NVDA": ["NASDAQ"],
    "GEV": ["NYSE", "NASDAQ"],
    "MKSI": ["NASDAQ"],
    "ZS": ["NYSE", "NASDAQ"],
    "GOOG": ["NASDAQ"],
}
BAR_HISTORY = 260
LOOKBACK_3M = 63

try:
    from tvDatafeed import Interval, TvDatafeed
    _tv_client = TvDatafeed()
except Exception as tv_error:  # pragma: no cover - fallback path below
    _tv_client = None
    print(f"# tvDatafeed unavailable: {tv_error}", file=sys.stderr)


def fetch_tv_rows(ticker, exchanges):
    """Daily bars from TradingView, trying each exchange in order."""
    if _tv_client is None:
        return None
    for exchange in exchanges:
        try:
            frame = _tv_client.get_hist(
                ticker, exchange, interval=Interval.in_daily, n_bars=BAR_HISTORY
            )
        except Exception:
            continue
        if frame is not None and len(frame) > 30:
            return [_row_from_frame(index, series) for index, series in frame.iterrows()]
    return None


def _row_from_frame(index, series):
    return {
        "date": str(index)[:10],
        "open": float(series["open"]),
        "high": float(series["high"]),
        "low": float(series["low"]),
        "close": float(series["close"]),
        "volume": float(series["volume"]),
    }


def fetch_yahoo_rows(ticker):
    """Daily bars from Yahoo v8 chart API (fallback when TradingView is down)."""
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        f"?range=1y&interval=1d"
    )
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read())
        result = payload["chart"]["result"][0]
        quotes = result["indicators"]["quote"][0]
        rows = []
        for position, timestamp in enumerate(result["timestamp"]):
            if quotes["close"][position] is None:
                continue
            day = datetime.fromtimestamp(timestamp, timezone.utc).date().isoformat()
            rows.append(
                {
                    "date": day,
                    "open": quotes["open"][position],
                    "high": quotes["high"][position],
                    "low": quotes["low"][position],
                    "close": quotes["close"][position],
                    "volume": quotes["volume"][position] or 0,
                }
            )
        return rows
    except Exception as yahoo_error:  # pragma: no cover
        print(f"# yahoo {ticker} failed: {yahoo_error}", file=sys.stderr)
        return None


def simple_moving_average(closes, window):
    if len(closes) < window:
        return None
    return sum(closes[-window:]) / window


def average_true_range(rows, window=14):
    true_ranges = []
    for position in range(1, len(rows)):
        high, low, previous_close = (
            rows[position]["high"],
            rows[position]["low"],
            rows[position - 1]["close"],
        )
        true_ranges.append(max(high - low, abs(high - previous_close), abs(low - previous_close)))
    if len(true_ranges) < window:
        return None
    return sum(true_ranges[-window:]) / window


def wilder_rsi(closes, window=14):
    if len(closes) < window + 1:
        return None
    gains, losses = [], []
    for position in range(1, len(closes)):
        change = closes[position] - closes[position - 1]
        gains.append(max(change, 0.0))
        losses.append(max(-change, 0.0))
    average_gain = sum(gains[:window]) / window
    average_loss = sum(losses[:window]) / window
    for position in range(window, len(gains)):
        average_gain = (average_gain * (window - 1) + gains[position]) / window
        average_loss = (average_loss * (window - 1) + losses[position]) / window
    if average_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + average_gain / average_loss)


def print_report(ticker, rows, source):
    last = rows[-1]
    closes = [row["close"] for row in rows]
    volumes = [row["volume"] for row in rows]
    average_volume_20 = sum(volumes[-21:-1]) / 20 if len(volumes) > 21 else None
    volume_ratio = volumes[-1] / average_volume_20 if average_volume_20 else 0.0
    range_3m_low = min(row["low"] for row in rows[-LOOKBACK_3M:])
    range_3m_high = max(row["high"] for row in rows[-LOOKBACK_3M:])
    bar_range = last["high"] - last["low"]
    close_location = (last["close"] - last["low"]) / bar_range if bar_range else None
    atr14 = average_true_range(rows)
    rsi14 = wilder_rsi(closes)

    print(f"\n### {ticker} (bars={len(rows)}, source={source})")
    print(
        f"date={last['date']} O={last['open']:.2f} H={last['high']:.2f} "
        f"L={last['low']:.2f} C={last['close']:.2f}"
    )
    print(f"chg_vs_prev_close={(last['close'] / closes[-2] - 1) * 100:+.2f}%")
    print(
        f"vol={volumes[-1]:,.0f} vol20={average_volume_20:,.0f} ratio={volume_ratio:.2f}x"
    )
    print(f"ATR14={atr14:.2f} ({(atr14 / last['close'] * 100):.2f}%) RSI14={rsi14:.1f}")
    print(
        f"SMA20={simple_moving_average(closes, 20):.2f} "
        f"SMA50={simple_moving_average(closes, 50):.2f} "
        f"SMA100={simple_moving_average(closes, 100):.2f}"
    )
    print(
        f"3M_low={range_3m_low:.2f} 3M_high={range_3m_high:.2f} "
        f"close_at_{close_location * 100:.1f}%_of_range"
    )
    print("last6_closes=" + " ".join(f"{close:.2f}" for close in closes[-6:]))
    print("last6_dates=" + " ".join(row["date"] for row in rows[-6:]))


def main():
    now = datetime.now(timezone(timedelta(hours=7)))
    print(f"# market probe {now.isoformat()} ICT")
    for ticker, exchanges in WATCHLIST.items():
        rows = fetch_tv_rows(ticker, exchanges)
        source = "tv"
        if rows is None:
            rows = fetch_yahoo_rows(ticker)
            source = "yahoo"
        if not rows:
            print(f"\n### {ticker} NO DATA")
            continue
        print_report(ticker, rows, source)


if __name__ == "__main__":
    main()
