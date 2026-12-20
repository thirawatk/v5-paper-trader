#!/usr/bin/env python3
"""Collect 3-expert panel context for the 07 Dec 2026 04:30 FULL run."""
import json
import warnings

import pandas as pd
import yfinance as yf

warnings.filterwarnings("ignore")

TICKERS = [
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
    "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
    "SPY",
]
OUTPUT_PATH = "/root/.hermes/profiles/trader/scripts/_ctx_1207.json"


def wilder_rsi(close: pd.Series, period: int = 14) -> float:
    delta = close.diff()
    avg_gain = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False).mean()
    avg_loss = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False).mean()
    rs = avg_gain / avg_loss
    return float(100 - (100 / (1 + rs.iloc[-1])))


def average_true_range(df: pd.DataFrame, period: int = 14) -> float:
    high, low, close = df["High"], df["Low"], df["Close"]
    true_range = pd.concat(
        [high - low, (high - close.shift()).abs(), (low - close.shift()).abs()],
        axis=1,
    ).max(axis=1)
    return float(true_range.ewm(alpha=1 / period, adjust=False).mean().iloc[-1])


def describe_bar(timestamp, row: pd.Series, avg_volume: float) -> dict:
    bar_range = row["High"] - row["Low"]
    close_location = (row["Close"] - row["Low"]) / bar_range * 100 if bar_range else 0.0
    return {
        "date": timestamp.strftime("%Y-%m-%d"),
        "O": round(float(row["Open"]), 2),
        "H": round(float(row["High"]), 2),
        "L": round(float(row["Low"]), 2),
        "C": round(float(row["Close"]), 2),
        "closeloc%": round(close_location, 1),
        "range%": round(bar_range / row["Close"] * 100, 2),
        "volx": round(float(row["Volume"]) / avg_volume, 2) if avg_volume else 0.0,
    }


def summarize_ticker(df: pd.DataFrame) -> dict:
    df = df.dropna(subset=["Close"])
    if len(df) < 30:
        return {"error": "insufficient history", "rows": len(df)}

    avg_volume = df["Volume"].iloc[-21:-1].mean()
    last_close = df["Close"].iloc[-1]
    sma100 = (
        round(float(df["Close"].rolling(100).mean().iloc[-1]), 2)
        if len(df) >= 100
        else None
    )
    return {
        "price": round(float(last_close), 2),
        "prev_close": round(float(df["Close"].iloc[-2]), 2),
        "chg%": round((last_close / df["Close"].iloc[-2] - 1) * 100, 2),
        "wilder_rsi14": round(wilder_rsi(df["Close"]), 1),
        "atr14": round(average_true_range(df), 2),
        "atr%": round(average_true_range(df) / float(last_close) * 100, 2),
        "sma20": round(float(df["Close"].rolling(20).mean().iloc[-1]), 2),
        "sma50": round(float(df["Close"].rolling(50).mean().iloc[-1]), 2),
        "sma100": sma100,
        "52w_high": round(float(df["High"].max()), 2),
        "20d_high": round(float(df["High"].iloc[-20:].max()), 2),
        "20d_low": round(float(df["Low"].iloc[-20:].min()), 2),
        "last_ts": df.index[-1].strftime("%Y-%m-%d"),
        "bars": [
            describe_bar(timestamp, row, avg_volume)
            for timestamp, row in df.tail(8).iterrows()
        ],
    }


def fetch_context(ticker: str) -> dict:
    try:
        history = yf.Ticker(ticker).history(period="6mo", auto_adjust=False)
        return summarize_ticker(history)
    except Exception as exc:  # noqa: BLE001 — one bad symbol must not abort the batch
        return {"error": str(exc)[:200]}


def print_summary(ticker: str, data: dict) -> None:
    if "error" in data:
        print(f"{ticker}: ERROR {data['error']}")
        return
    print(
        f"\n=== {ticker} last={data['last_ts']} C={data['price']} "
        f"chg={data['chg%']:+.2f}% RSI14W={data['wilder_rsi14']} "
        f"ATR={data['atr14']} ({data['atr%']}%)"
    )
    print(
        f"    SMA20={data['sma20']} SMA50={data['sma50']} SMA100={data['sma100']} "
        f"20dH={data['20d_high']} 20dL={data['20d_low']} 52wH={data['52w_high']}"
    )
    for bar in data["bars"]:
        print(
            f"    {bar['date']} O{bar['O']} H{bar['H']} L{bar['L']} C{bar['C']} "
            f"loc{bar['closeloc%']}% rng{bar['range%']}% vol{bar['volx']}x"
        )


def main() -> None:
    context = {ticker: fetch_context(ticker) for ticker in TICKERS}
    with open(OUTPUT_PATH, "w") as handle:
        json.dump(context, handle, indent=1)
    for ticker, data in context.items():
        print_summary(ticker, data)


if __name__ == "__main__":
    main()
