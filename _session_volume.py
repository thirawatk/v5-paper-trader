"""Volume ratio for the last COMPLETED US session per ticker.

The live daily bar is a few minutes old at the 21:30 ICT fire, so its volume
ratio is meaningless. This walks back to the last finished session and divides
its volume by the average of the five sessions before it, which is the number
the Entry Monitor table reports.
"""
import json
import sys

from tvDatafeed import Interval
from tv_feed import get_client

TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
           "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN"]
EXCHANGES = {
    "GOOG": ["NASDAQ"], "RDDT": ["NYSE"], "GDDY": ["NYSE"], "NVDU": ["AMEX", "NASDAQ"],
    "ZS": ["NYSE", "NASDAQ"], "BCC": ["NYSE", "NASDAQ"], "FBK": ["NYSE", "NASDAQ"],
    "AMZN": ["NASDAQ"], "MRVL": ["NASDAQ", "NYSE"], "GEV": ["NYSE", "NASDAQ"],
    "MKSI": ["NASDAQ"], "OPEN": ["NASDAQ"], "ACMR": ["NASDAQ", "NYSE"],
    "AMKR": ["NASDAQ", "NYSE"], "CRWV": ["NASDAQ", "NYSE"], "WTM": ["NYSE"],
    "ITRN": ["NASDAQ"],
}
BARS = 12
AVERAGE_WINDOW = 5


def completed_session(ticker: str):
    """(session date, volume ratio, close) for the last finished session."""
    for exchange in EXCHANGES.get(ticker, ["NASDAQ", "NYSE", "AMEX"]):
        try:
            frame = get_client().get_hist(symbol=ticker, exchange=exchange,
                                          interval=Interval.in_daily, n_bars=BARS)
        except Exception as exc:  # try the next exchange
            print(f"WARN {ticker}@{exchange}: {exc}", file=sys.stderr)
            continue
        if frame is None or frame.empty:
            continue
        frame = frame.dropna(subset=["close", "volume"])
        if len(frame) < AVERAGE_WINDOW + 2:
            continue
        volumes = [float(value) for value in frame["volume"]]
        session_index = len(volumes) - 2  # everything after it is the live bar
        baseline = volumes[session_index - AVERAGE_WINDOW:session_index]
        average = sum(baseline) / len(baseline) if baseline else 0.0
        return {
            "ticker": ticker,
            "session": str(frame.index[session_index])[:10],
            "volume": int(volumes[session_index]),
            "avg_vol5": int(average),
            "vol_ratio": round(volumes[session_index] / average, 2) if average else None,
            "close": round(float(frame["close"].iloc[session_index]), 2),
        }
    return {"ticker": ticker, "error": "no data"}


print(json.dumps([completed_session(ticker) for ticker in TICKERS], indent=0))
