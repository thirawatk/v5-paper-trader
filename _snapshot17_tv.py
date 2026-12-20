"""TradingView daily snapshot for the 17-ticker Entry Monitor watchlist.

Yahoo is rate-limiting this host (HTTP 429), so this reads TradingView via the
shared logged-in `tv_feed` client and emits the same shape as `_snapshot17.py`:
price, delta vs prior close, RSI-14, SMA20/50/100, volume ratio, 20-day range.
The final daily bar is today's live bar while the US session is open.
"""
import json
import sys

from tvDatafeed import Interval
from tv_feed import get_client

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
           "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN"]
TV_EXCHANGES = {
    "GOOG": ["NASDAQ"], "RDDT": ["NYSE"], "GDDY": ["NYSE"], "NVDU": ["AMEX", "NASDAQ"],
    "ZS": ["NYSE", "NASDAQ"], "BCC": ["NYSE", "NASDAQ"], "FBK": ["NYSE", "NASDAQ"],
    "AMZN": ["NASDAQ"], "MRVL": ["NASDAQ", "NYSE"], "GEV": ["NYSE", "NASDAQ"],
    "MKSI": ["NASDAQ"], "OPEN": ["NASDAQ"], "ACMR": ["NASDAQ", "NYSE"],
    "AMKR": ["NASDAQ", "NYSE"], "CRWV": ["NASDAQ", "NYSE"], "WTM": ["NYSE"],
    "ITRN": ["NASDAQ"],
}
BARS = 150
RSI_PERIOD = 14


def fetch_daily(ticker: str):
    """First exchange that returns a non-empty frame, else None."""
    for exchange in TV_EXCHANGES.get(ticker, ["NASDAQ", "NYSE", "AMEX"]):
        try:
            frame = get_client().get_hist(symbol=ticker, exchange=exchange,
                                          interval=Interval.in_daily, n_bars=BARS)
        except Exception as exc:  # one bad exchange must not kill the sweep
            print(f"WARN {ticker}@{exchange}: {exc}", file=sys.stderr)
            frame = None
        if frame is not None and not frame.empty:
            return frame.dropna(subset=["close", "high", "low", "volume"])
    return None


def wilder_rsi(closes: list[float], period: int = RSI_PERIOD):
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
    frame = fetch_daily(ticker)
    if frame is None or len(frame) < 5:
        return {"ticker": ticker, "error": "no TradingView data"}
    closes = [float(value) for value in frame["close"]]
    opens = [float(value) for value in frame["open"]]
    highs = [float(value) for value in frame["high"]]
    lows = [float(value) for value in frame["low"]]
    volumes = [float(value) for value in frame["volume"]]
    previous_close = closes[-2]
    prior_volumes = volumes[-6:-1]
    average_volume = sum(prior_volumes) / len(prior_volumes) if prior_volumes else 0.0
    rsi_value = wilder_rsi(closes)
    last_time = frame.index[-1]
    return {
        "ticker": ticker,
        "price": round(closes[-1], 2),
        "prev_close": round(previous_close, 2),
        "delta_pct": round((closes[-1] / previous_close - 1.0) * 100.0, 2),
        "day_o": round(opens[-1], 2),
        "day_h": round(highs[-1], 2),
        "day_l": round(lows[-1], 2),
        "rsi14": round(rsi_value, 1) if rsi_value is not None else None,
        "sma20": simple_moving_average(closes, 20),
        "sma50": simple_moving_average(closes, 50),
        "sma100": simple_moving_average(closes, 100),
        "volume": int(volumes[-1]),
        "avg_vol5": int(average_volume),
        "vol_ratio": round(volumes[-1] / average_volume, 2) if average_volume else None,
        "last_bar": str(last_time),
        "hi_20d": round(max(closes[-20:]), 2),
        "lo_20d": round(min(closes[-20:]), 2),
    }


print(json.dumps([snapshot(ticker) for ticker in TICKERS], indent=0))
