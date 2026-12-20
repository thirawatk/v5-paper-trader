"""Daily bars + key levels for the 05 Nov 2026 entry-monitor expert review."""

import json
import urllib.request

TICKERS = ("ZS", "MKSI", "FBK", "OPEN", "GEV", "MRVL", "AMZN", "SPY")
TV_EXCHANGES = {
    "ZS": ("NYSE",),
    "MKSI": ("NASDAQ",),
    "FBK": ("NYSE",),
    "OPEN": ("NASDAQ",),
    "GEV": ("NYSE", "NASDAQ"),
    "MRVL": ("NASDAQ",),
    "AMZN": ("NASDAQ",),
    "SPY": ("AMEX",),
}
BAR_COUNT = 120
RECENT_BARS = 8
YAHOO_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=1y&interval=1d"
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64)"


def fetch_tradingview_daily(ticker):
    from tvDatafeed import Interval
    from tv_feed import get_client

    client = get_client()
    for exchange in TV_EXCHANGES.get(ticker, ("NASDAQ",)):
        try:
            frame = client.get_hist(
                symbol=ticker, exchange=exchange, interval=Interval.in_daily, n_bars=BAR_COUNT
            )
        except Exception:
            continue
        if frame is not None and len(frame) > 20:
            return [
                {
                    "open": float(row.open),
                    "high": float(row.high),
                    "low": float(row.low),
                    "close": float(row.close),
                    "volume": float(row.volume),
                }
                for row in frame.itertuples()
            ]
    return None


def fetch_yahoo_daily(ticker):
    request = urllib.request.Request(
        YAHOO_URL.format(ticker=ticker), headers={"User-Agent": USER_AGENT}
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        payload = json.loads(response.read())
    quotes = payload["chart"]["result"][0]["indicators"]["quote"][0]
    bars = []
    for index, close in enumerate(quotes["close"]):
        if close is None:
            continue
        bars.append(
            {
                "open": quotes["open"][index],
                "high": quotes["high"][index],
                "low": quotes["low"][index],
                "close": close,
                "volume": quotes["volume"][index] or 0.0,
            }
        )
    return bars[-BAR_COUNT:]


def fetch_daily_bars(ticker):
    try:
        bars = fetch_tradingview_daily(ticker)
    except Exception:
        bars = None
    if bars:
        return bars
    try:
        return fetch_yahoo_daily(ticker)
    except Exception as error:
        print(f"{ticker}: no data ({error})")
        return None


def average_true_range(bars, period=14):
    true_ranges = []
    for previous, current in zip(bars, bars[1:]):
        true_ranges.append(
            max(
                current["high"] - current["low"],
                abs(current["high"] - previous["close"]),
                abs(current["low"] - previous["close"]),
            )
        )
    window = true_ranges[-period:]
    return sum(window) / len(window) if window else 0.0


def describe_ticker(ticker, bars):
    closes = [bar["close"] for bar in bars]
    volumes = [bar["volume"] for bar in bars if bar["volume"]]
    last = bars[-1]
    simple_mas = {
        period: sum(closes[-period:]) / period
        for period in (10, 20, 50, 100)
        if len(closes) >= period
    }
    average_volume_20 = sum(volumes[-20:]) / len(volumes[-20:]) if volumes else 0.0
    lines = [
        f"{ticker}: close {last['close']:.2f} | ATR14 {average_true_range(bars):.2f} | "
        f"3M close hi/lo {max(closes[-63:]):.2f}/{min(closes[-63:]):.2f} | "
        f"20d close hi/lo {max(closes[-20:]):.2f}/{min(closes[-20:]):.2f}",
        "  SMAs: " + " ".join(f"{period}={value:.2f}" for period, value in simple_mas.items()),
    ]
    if average_volume_20:
        lines.append(
            f"  avg20 vol {average_volume_20:,.0f} | last vol {last['volume']:,.0f} "
            f"({last['volume'] / average_volume_20:.2f}x)"
        )
    lines.append(f"  last {RECENT_BARS} daily bars (O H L C V), newest last:")
    for index, bar in enumerate(bars[-RECENT_BARS:]):
        lines.append(
            f"   {index}: O {bar['open']:.2f} H {bar['high']:.2f} L {bar['low']:.2f} "
            f"C {bar['close']:.2f} V {bar['volume']:,.0f}"
        )
    return "\n".join(lines)


def main():
    for ticker in TICKERS:
        bars = fetch_daily_bars(ticker)
        if bars:
            print(describe_ticker(ticker, bars))


if __name__ == "__main__":
    main()
