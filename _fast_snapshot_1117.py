"""Indicator snapshot for the 18 monitored tickers: Wilder RSI, volume ratio, SMA stack, ATR."""
import json
import time
import urllib.request

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
           "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
CHART_URL = ("https://query1.finance.yahoo.com/v8/finance/chart/{t}"
             "?range=1y&interval=1d&includePrePost=false")
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
RSI_PERIOD = 14


def fetch_bars(ticker):
    """Return list of (close, volume) daily bars, oldest first, nulls dropped."""
    request = urllib.request.Request(CHART_URL.format(t=ticker), headers=HEADERS)
    payload = json.load(urllib.request.urlopen(request, timeout=15))
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    bars = [(close, volume) for close, volume in zip(quote["close"], quote["volume"])
            if close is not None]
    return bars


def sma(values, period):
    return sum(values[-period:]) / period if len(values) >= period else None


def wilder_rsi(closes, period=RSI_PERIOD):
    """Wilder-smoothed RSI — the standard definition, unlike a simple mean of changes."""
    if len(closes) < period + 1:
        return None
    gains, losses = [], []
    for index in range(1, len(closes)):
        delta = closes[index] - closes[index - 1]
        gains.append(max(delta, 0.0))
        losses.append(max(-delta, 0.0))
    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period
    for index in range(period, len(gains)):
        avg_gain = (avg_gain * (period - 1) + gains[index]) / period
        avg_loss = (avg_loss * (period - 1) + losses[index]) / period
    if avg_loss == 0:
        return 100.0
    relative_strength = avg_gain / avg_loss
    return 100.0 - 100.0 / (1.0 + relative_strength)


def atr(closes, period=14):
    """True range is approximated from closes when high/low are unavailable."""
    true_ranges = [abs(closes[i] - closes[i - 1]) for i in range(1, len(closes))]
    if len(true_ranges) < period:
        return None
    return sum(true_ranges[-period:]) / period


def describe(ticker, bars):
    closes = [close for close, _ in bars]
    volumes = [volume for _, volume in bars if volume]
    price = closes[-1]
    change_percent = (price / closes[-2] - 1.0) * 100.0 if len(closes) > 1 else None
    volume_ratio = (volumes[-1] / sma(volumes, 20)) if volumes and sma(volumes, 20) else None
    sma20, sma50, sma100 = sma(closes, 20), sma(closes, 50), sma(closes, 100)
    last_five = closes[-5:]
    down_days = sum(1 for i in range(1, len(last_five)) if last_five[i] < last_five[i - 1])
    quarter = closes[-63:]
    print(f"{ticker:5s} px={price:8.2f} chg={change_percent:+6.2f}% "
          f"rsiW={wilder_rsi(closes):5.1f} volx={volume_ratio:4.2f} "
          f"sma20={sma20:8.2f} sma50={sma50:8.2f} sma100={sma100:8.2f} "
          f"atr={atr(closes):6.2f} 5d={down_days}D/{4 - down_days}U "
          f"3mHi={max(quarter):8.2f} 3mLo={min(quarter):8.2f}")


def main():
    for ticker in TICKERS:
        try:
            describe(ticker, fetch_bars(ticker))
        except Exception as exc:  # network / rate limit — record and continue
            print(ticker, "ERR", str(exc)[:70])
        time.sleep(0.4)


if __name__ == "__main__":
    main()
