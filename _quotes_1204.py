#!/usr/bin/env python3
"""Compact quote pull for the core Entry Monitor universe (table rows only)."""

import json
import sys

import yfinance as yf

TICKERS = [
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
    "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
]
BARS = 25


def quote_rows(ticker: str) -> dict:
    history = yf.Ticker(ticker).history(period="3mo", interval="1d", auto_adjust=False)
    if history is None or len(history) < BARS:
        return {"ticker": ticker, "error": "insufficient history"}
    close = history["Close"]
    previous_close = close.iloc[-2]
    return {
        "ticker": ticker,
        "close": round(float(close.iloc[-1]), 2),
        "change_pct": round(float(close.iloc[-1] / previous_close - 1) * 100, 2),
        "sma20": round(float(close.rolling(20).mean().iloc[-1]), 2),
        "sma50": round(float(close.rolling(50).mean().iloc[-1]), 2)
        if len(close) >= 50
        else None,
    }


def main() -> None:
    rows = [quote_rows(ticker) for ticker in TICKERS]
    print(json.dumps(rows, indent=0))


if __name__ == "__main__":
    main()
