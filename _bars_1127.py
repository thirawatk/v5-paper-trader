#!/usr/bin/env python3
"""Clean OHLC dump (Yahoo chart v8) — index-aligned, null rows dropped by timestamp."""
import json
import urllib.request
from datetime import datetime, timezone


def fetch_daily(ticker, range_str="3mo"):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range={range_str}&interval=1d"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read())


def clean_bars(ticker, range_str="3mo"):
    payload = fetch_daily(ticker, range_str)
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    bars = []
    for index, stamp in enumerate(result["timestamp"]):
        close = quote["close"][index]
        if close is None:
            continue
        bars.append({
            "date": datetime.fromtimestamp(stamp, tz=timezone.utc).strftime("%Y-%m-%d"),
            "open": round(quote["open"][index], 2),
            "high": round(quote["high"][index], 2),
            "low": round(quote["low"][index], 2),
            "close": round(close, 2),
            "volume": quote["volume"][index],
        })
    return bars


def summarise(ticker):
    bars = clean_bars(ticker)
    closes = [b["close"] for b in bars]
    volumes = [b["volume"] for b in bars]
    avg_volume_20 = sum(volumes[-20:]) / 20
    print(f"\n=== {ticker} — last {min(8, len(bars))} bars (3mo clean, n={len(bars)}) ===")
    for bar in bars[-8:]:
        volume_ratio = bar["volume"] / avg_volume_20 if avg_volume_20 else 0
        print(
            f"{bar['date']} O{bar['open']:>9.2f} H{bar['high']:>9.2f} "
            f"L{bar['low']:>9.2f} C{bar['close']:>9.2f} vol {volume_ratio:.2f}x"
        )
    print(f"SMA20 {sum(closes[-20:]) / 20:.2f} | SMA50 {sum(closes[-50:]) / 50:.2f} | "
          f"3M high {max(b['high'] for b in bars):.2f} | 3M low {min(b['low'] for b in bars):.2f}")


for symbol in ["WTM", "GDDY", "AMZN"]:
    summarise(symbol)
