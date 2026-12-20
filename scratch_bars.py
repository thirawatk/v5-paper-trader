"""Fetch OHLCV bars from Yahoo for the names the monitor reported on."""
import json
import urllib.request

USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64)"
DATETIME_FMT = "%Y-%m-%d"


def fetch_daily_bars(symbol, bar_range="1mo"):
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
        f"?range={bar_range}&interval=1d"
    )
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        payload = json.loads(response.read())["chart"]["result"][0]

    timestamps = payload["timestamp"]
    quote = payload["indicators"]["quote"][0]
    bars = []
    for index, ts in enumerate(timestamps):
        close = quote["close"][index]
        if close is None:
            continue
        bar_date = __import__("datetime").datetime.utcfromtimestamp(ts).strftime(DATETIME_FMT)
        bars.append(
            {
                "date": bar_date,
                "open": quote["open"][index],
                "high": quote["high"][index],
                "low": quote["low"][index],
                "close": close,
                "volume": quote["volume"][index],
            }
        )
    return bars


def simple_moving_average(values, period):
    if len(values) < period:
        return None
    return sum(values[-period:]) / period


def close_location(bar):
    """Where the close sits inside the bar range: 0% = on the low, 100% = on the high."""
    swept_range = bar["high"] - bar["low"]
    if swept_range == 0:
        return 50.0
    return (bar["close"] - bar["low"]) / swept_range * 100.0


if __name__ == "__main__":
    for symbol in ["SPY", "AMZN", "SVXY"]:
        try:
            bars = fetch_daily_bars(symbol)
        except Exception as exc:  # network/parse failure must not kill the run
            print(f"== {symbol} == FETCH FAILED: {exc}")
            continue

        closes = [bar["close"] for bar in bars]
        prior_volumes = [bar["volume"] for bar in bars[:-1]]
        average_volume_20 = sum(prior_volumes[-20:]) / 20 if prior_volumes else 0
        last_bar = bars[-1]
        prior_close = bars[-2]["close"]

        print(f"== {symbol} ==")
        for bar in bars[-8:]:
            volume_ratio = bar["volume"] / average_volume_20 if average_volume_20 else 0
            print(
                f'  {bar["date"]} O{bar["open"]:.2f} H{bar["high"]:.2f} '
                f'L{bar["low"]:.2f} C{bar["close"]:.2f} '
                f'loc{close_location(bar):.0f}% vol{volume_ratio:.2f}x'
            )
        change_pct = (last_bar["close"] / prior_close - 1) * 100
        print(f'  last {last_bar["close"]:.2f} ({change_pct:+.2f}%) vs prior close')
        print(f'  SMA20 {simple_moving_average(closes, 20):.2f}')
