"""Live intraday quote probe via TradingView's 1-hour frame.

Used when the daily sweep returns a stale (pre-session) bar: the last hourly
bar carries the current session price, high and low. Tickers are passed on the
command line; the exchange list comes from EXCHANGES with a US default.
"""
import json
import sys

from tvDatafeed import Interval
from tv_feed import get_client

EXCHANGES = {
    "GOOG": ["NASDAQ"], "RDDT": ["NYSE"], "GDDY": ["NYSE"], "NVDU": ["AMEX", "NASDAQ"],
    "ZS": ["NYSE", "NASDAQ"], "BCC": ["NYSE", "NASDAQ"], "FBK": ["NYSE", "NASDAQ"],
    "AMZN": ["NASDAQ"], "MRVL": ["NASDAQ", "NYSE"], "GEV": ["NYSE", "NASDAQ"],
    "MKSI": ["NASDAQ"], "OPEN": ["NASDAQ"], "ACMR": ["NASDAQ", "NYSE"],
    "AMKR": ["NASDAQ", "NYSE"], "CRWV": ["NASDAQ", "NYSE"], "WTM": ["NYSE"],
    "ITRN": ["NASDAQ"],
}
DEFAULT_EXCHANGES = ["NASDAQ", "NYSE", "AMEX"]
HOURLY_BARS = 12


def hourly_quote(ticker: str):
    """Last actionable hourly bar for one exchange, or None when unfetchable."""
    for exchange in EXCHANGES.get(ticker, DEFAULT_EXCHANGES):
        try:
            frame = get_client().get_hist(symbol=ticker, exchange=exchange,
                                          interval=Interval.in_1_hour, n_bars=HOURLY_BARS)
        except Exception as exc:  # keep scanning the remaining exchanges
            print(f"WARN {ticker}@{exchange}: {exc}", file=sys.stderr)
            continue
        if frame is None or frame.empty:
            continue
        frame = frame.dropna(subset=["close"])
        return {
            "ticker": ticker,
            "exchange": exchange,
            "bar_time": str(frame.index[-1]),
            "last": round(float(frame["close"].iloc[-1]), 2),
            "prev_bar_close": round(float(frame["close"].iloc[-2]), 2) if len(frame) > 1 else None,
            "high": round(float(frame["high"].iloc[-1]), 2),
            "low": round(float(frame["low"].iloc[-1]), 2),
            "volume": int(float(frame["volume"].iloc[-1])),
        }
    return {"ticker": ticker, "error": "no hourly data"}


tickers = sys.argv[1:] or sorted(EXCHANGES)
print(json.dumps([hourly_quote(ticker) for ticker in tickers], indent=0))
