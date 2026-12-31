#!/usr/bin/env python3
"""Full-history indicator context for the VOO/VXUS long-term DCA review.

Computes Wilder RSI(14) and ATR(14) seeded on the full 2-year series (never a
short window), plus SMAs, EMA200, 52-week range, drawdown, crude 6-month volume
profile and SPY correlations. Prints one JSON blob for the expert prompts.
"""
import json
import urllib.request
from datetime import datetime, timezone, timedelta

BKK = timezone(timedelta(hours=7))
TICKERS = ("VOO", "VXUS")
BENCHMARK = "SPY"
RSI_PERIOD = 14
ATR_PERIOD = 14
PROFILE_BINS = 20
VALUE_AREA_SHARE = 0.70
ANN_TRADING_DAYS = 252


def fetch_daily_bars(ticker, period="2y", interval="1d"):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           f"?range={period}&interval={interval}")
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.loads(response.read())
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    bars = []
    for index, timestamp in enumerate(result["timestamp"]):
        close = quote["close"][index]
        if close is None:
            continue
        bars.append({
            "timestamp": timestamp,
            "high": quote["high"][index],
            "low": quote["low"][index],
            "close": close,
            "volume": quote["volume"][index] or 0,
        })
    return bars


def wilder_rsi(closes, period=RSI_PERIOD):
    if len(closes) < period + 1:
        return 50.0
    avg_gain, avg_loss = _seed_average_change(closes[: period + 1], period)
    for index in range(period + 1, len(closes)):
        change = closes[index] - closes[index - 1]
        avg_gain = (avg_gain * (period - 1) + max(change, 0.0)) / period
        avg_loss = (avg_loss * (period - 1) + abs(min(change, 0.0))) / period
    if avg_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def _seed_average_change(window, period):
    gains = sum(max(window[i] - window[i - 1], 0.0) for i in range(1, len(window)))
    losses = sum(abs(min(window[i] - window[i - 1], 0.0)) for i in range(1, len(window)))
    return gains / period, losses / period


def wilder_atr(bars, period=ATR_PERIOD):
    true_ranges = _true_ranges(bars)
    if not true_ranges:
        return 0.0
    if len(true_ranges) < period:
        return sum(true_ranges) / len(true_ranges)
    atr = sum(true_ranges[:period]) / period
    for true_range in true_ranges[period:]:
        atr = (atr * (period - 1) + true_range) / period
    return atr


def _true_ranges(bars):
    return [
        max(
            bars[i]["high"] - bars[i]["low"],
            abs(bars[i]["high"] - bars[i - 1]["close"]),
            abs(bars[i]["low"] - bars[i - 1]["close"]),
        )
        for i in range(1, len(bars))
    ]


def simple_average(values, period):
    return sum(values[-period:]) / period if len(values) >= period else None


def exponential_average(values, period):
    if len(values) < period:
        return None
    smoothing = 2 / (period + 1)
    average = sum(values[:period]) / period
    for value in values[period:]:
        average = (value - average) * smoothing + average
    return average


def volume_profile(bars, bins=PROFILE_BINS, value_area_share=VALUE_AREA_SHARE):
    """Bucket traded volume by typical price to locate VPOC and value area."""
    lowest = min(bar["low"] for bar in bars)
    highest = max(bar["high"] for bar in bars)
    if highest <= lowest:
        return None
    step = (highest - lowest) / bins
    volumes = [0.0] * bins
    for bar in bars:
        typical = (bar["high"] + bar["low"] + bar["close"]) / 3
        volumes[min(bins - 1, max(0, int((typical - lowest) / step)))] += bar["volume"]
    peak = max(range(bins), key=lambda i: volumes[i])
    low_index, high_index = _value_area_bounds(volumes, peak, value_area_share)
    return {
        "vpoc": round(lowest + (peak + 0.5) * step, 2),
        "vah": round(lowest + (high_index + 1) * step, 2),
        "val": round(lowest + low_index * step, 2),
    }


def _value_area_bounds(volumes, peak, share):
    total = sum(volumes) or 1.0
    low_index = high_index = peak
    accumulated = volumes[peak]
    while accumulated / total < share:
        left = volumes[low_index - 1] if low_index > 0 else -1
        right = volumes[high_index + 1] if high_index < len(volumes) - 1 else -1
        if left < 0 and right < 0:
            break
        if right > left:
            high_index += 1
            accumulated += volumes[high_index]
        else:
            low_index -= 1
            accumulated += volumes[low_index]
    return low_index, high_index


def return_correlation(first_bars, second_bars, sessions=20):
    first = {bar["timestamp"]: bar["close"] for bar in first_bars}
    second = {bar["timestamp"]: bar["close"] for bar in second_bars}
    stamps = sorted(set(first) & set(second))[-(sessions + 1):]
    if len(stamps) < 6:
        return None
    first_returns = [first[stamps[i]] / first[stamps[i - 1]] - 1 for i in range(1, len(stamps))]
    second_returns = [second[stamps[i]] / second[stamps[i - 1]] - 1 for i in range(1, len(stamps))]
    first_mean = sum(first_returns) / len(first_returns)
    second_mean = sum(second_returns) / len(second_returns)
    covariance = sum((a - first_mean) * (b - second_mean) for a, b in zip(first_returns, second_returns))
    first_dev = sum((a - first_mean) ** 2 for a in first_returns) ** 0.5
    second_dev = sum((b - second_mean) ** 2 for b in second_returns) ** 0.5
    if not first_dev or not second_dev:
        return None
    return round(covariance / (first_dev * second_dev), 3)


def annualized_realized_vol(closes, sessions=20):
    returns = [closes[i] / closes[i - 1] - 1 for i in range(len(closes) - sessions, len(closes))]
    mean = sum(returns) / len(returns)
    variance = sum((r - mean) ** 2 for r in returns) / max(1, len(returns) - 1)
    return round(variance ** 0.5 * (ANN_TRADING_DAYS ** 0.5) * 100, 1)


def summarize_ticker(bars, benchmark_bars):
    closes = [bar["close"] for bar in bars]
    price = closes[-1]
    high_52w = max(bar["high"] for bar in bars[-252:])
    low_52w = min(bar["low"] for bar in bars[-252:])
    atr = wilder_atr(bars)
    return {
        "bars_used": len(bars),
        "price": round(price, 2),
        "chg_pct": round((price / closes[-2] - 1) * 100, 2),
        "rsi_wilder_full_series": round(wilder_rsi(closes), 1),
        "atr14": round(atr, 2),
        "atr_pct": round(atr / price * 100, 2),
        "sma50": _rounded_or_none(simple_average(closes, 50)),
        "sma100": _rounded_or_none(simple_average(closes, 100)),
        "ema200": _rounded_or_none(exponential_average(closes, 200)),
        "high_52w": round(high_52w, 2),
        "low_52w": round(low_52w, 2),
        "drawdown_pct": round((price - high_52w) / high_52w * 100, 2),
        "pct_from_52w_low": round((price / low_52w - 1) * 100, 2),
        "realized_vol_20d_annual_pct": annualized_realized_vol(closes),
        "profile_6m": volume_profile(bars[-126:]),
        "corr_20d_vs_spy": return_correlation(bars, benchmark_bars, 20),
        "corr_60d_vs_spy": return_correlation(bars, benchmark_bars, 60),
    }


def _rounded_or_none(value):
    return round(value, 2) if value is not None else None


def main():
    bars_by_ticker = {ticker: fetch_daily_bars(ticker) for ticker in TICKERS + (BENCHMARK,)}
    benchmark_bars = bars_by_ticker[BENCHMARK]
    context = {
        "as_of": datetime.now(BKK).strftime("%Y-%m-%d %H:%M ICT"),
        "tickers": {
            ticker: summarize_ticker(bars_by_ticker[ticker], benchmark_bars)
            for ticker in TICKERS
        },
    }
    print(json.dumps(context, indent=2))


if __name__ == "__main__":
    main()
