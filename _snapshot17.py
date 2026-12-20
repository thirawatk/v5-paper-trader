"""Fast quote + indicator snapshot for the 17-ticker Entry Monitor watchlist.

Yahoo v8 chart endpoint (v7/quote returns 401). Daily bars, RSI-14,
SMA20/50/100, volume ratio vs the prior 5 sessions, and the latest price
(today's partial bar once the US session opens). Writes JSON to stdout.
"""
import json
import sys
import urllib.request

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
           "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN"]
USER_AGENT = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/120 Safari/537.36")
RSI_PERIOD = 14


def fetch_chart(ticker: str, range_str: str = "6mo", interval: str = "1d"):
    """Return the parsed Yahoo chart payload, or None when the request fails."""
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           f"?range={range_str}&interval={interval}&includePrePost=false")
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return json.load(response)
    except Exception as exc:  # network is best-effort; caller reports the gap
        print(f"WARN {ticker}: {exc}", file=sys.stderr)
        return None


def to_bars(payload: dict) -> list[dict]:
    """Flatten a Yahoo chart payload into bars, dropping null closes."""
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    bars = []
    for i, ts in enumerate(result["timestamp"]):
        close = quote["close"][i]
        if close is None:
            continue
        bars.append({"t": ts, "o": quote["open"][i], "h": quote["high"][i],
                     "l": quote["low"][i], "c": close,
                     "v": quote["volume"][i] or 0})
    return bars


def wilder_rsi(closes: list[float], period: int = RSI_PERIOD):
    """Wilder-smoothed RSI, or None when there are too few closes."""
    if len(closes) < period + 1:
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
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def simple_moving_average(closes: list[float], window: int):
    return round(sum(closes[-window:]) / window, 2) if len(closes) >= window else None


def snapshot(ticker: str) -> dict:
    payload = fetch_chart(ticker)
    if not payload or payload.get("chart", {}).get("result") is None:
        return {"ticker": ticker, "error": "no data"}
    bars = to_bars(payload)
    if not bars:
        return {"ticker": ticker, "error": "empty series"}
    latest = bars[-1]
    closes = [bar["c"] for bar in bars]
    previous_close = bars[-2]["c"] if len(bars) > 1 else latest["c"]
    prior_volumes = [bar["v"] for bar in bars[-6:-1]]
    average_volume = sum(prior_volumes) / len(prior_volumes) if prior_volumes else 0
    rsi_value = wilder_rsi(closes)
    return {
        "ticker": ticker,
        "price": round(latest["c"], 2),
        "prev_close": round(previous_close, 2),
        "delta_pct": round((latest["c"] / previous_close - 1.0) * 100.0, 2),
        "day_o": round(latest["o"], 2) if latest["o"] else None,
        "day_h": round(latest["h"], 2) if latest["h"] else None,
        "day_l": round(latest["l"], 2) if latest["l"] else None,
        "rsi14": round(rsi_value, 1) if rsi_value is not None else None,
        "sma20": simple_moving_average(closes, 20),
        "sma50": simple_moving_average(closes, 50),
        "sma100": simple_moving_average(closes, 100),
        "volume": latest["v"],
        "avg_vol5": int(average_volume),
        "vol_ratio": round(latest["v"] / average_volume, 2) if average_volume else None,
        "last_bar_ts": latest["t"],
        "hi_20d": round(max(closes[-20:]), 2),
        "lo_20d": round(min(closes[-20:]), 2),
    }


print(json.dumps([snapshot(ticker) for ticker in TICKERS], indent=0))
