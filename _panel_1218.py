#!/usr/bin/env python3
"""Verified Wilder-seeded RSI14/ATR14 panel math for the 18 Dec 2026 04:30 ICT review.

The monitor's RSI is a simple average and disagrees with Wilder on extreme names.
This seeds Wilder properly on 6 months of daily bars, then reports RSI(W), ATR14,
close location, volume ratio, moving averages and the 6m low for every name the
entry monitor watched.

Usage:
    /usr/local/lib/hermes-agent/venv/bin/python3 _panel_1218.py
"""
import json
import sys

import numpy as np
import pandas as pd
import yfinance as yf

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
OUTPUT_PATH = f"{SCRIPTS}/_bars_1218.json"
HISTORY = "6mo"
RSI_PERIOD = 14
ATR_PERIOD = 14
VOLUME_LOOKBACK = 21
SIX_MONTH_BARS = 126

WATCH = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
         "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
         "TRMB", "EQIX", "AVGO", "SPY"]


def wilder_rsi(close: pd.Series, period: int = RSI_PERIOD) -> pd.Series:
    delta = close.diff()
    average_gain = delta.clip(lower=0.0).ewm(
        alpha=1 / period, adjust=False, min_periods=period).mean()
    average_loss = (-delta.clip(upper=0.0)).ewm(
        alpha=1 / period, adjust=False, min_periods=period).mean()
    relative_strength = average_gain / average_loss.replace(0, np.nan)
    return 100 - 100 / (1 + relative_strength)


def wilder_atr(frame: pd.DataFrame, period: int = ATR_PERIOD) -> pd.Series:
    high, low, close = frame["High"], frame["Low"], frame["Close"]
    previous_close = close.shift(1)
    true_range = pd.concat([
        high - low,
        (high - previous_close).abs(),
        (low - previous_close).abs(),
    ], axis=1).max(axis=1)
    return true_range.ewm(alpha=1 / period, adjust=False, min_periods=period).mean()


def close_location_pct(frame: pd.DataFrame) -> float:
    last = frame.iloc[-1]
    span = last["High"] - last["Low"]
    if span <= 0:
        return 50.0
    return float((last["Close"] - last["Low"]) / span * 100)


def extract_frame(raw: pd.DataFrame, ticker: str) -> pd.DataFrame | None:
    if isinstance(raw.columns, pd.MultiIndex):
        if ticker not in raw.columns.get_level_values(0):
            return None
        return raw[ticker].dropna(subset=["Close"]).copy()
    return raw.dropna(subset=["Close"]).copy()


def describe_ticker(ticker: str, frame: pd.DataFrame) -> dict | None:
    if len(frame) < 80:
        print(f"{ticker}: only {len(frame)} bars — insufficient Wilder seed",
              file=sys.stderr)
        return None
    frame["RSI14"] = wilder_rsi(frame["Close"])
    frame["ATR14"] = wilder_atr(frame)
    last = frame.iloc[-1]
    close = float(last["Close"])
    atr = float(last["ATR14"])
    average_volume = float(frame["Volume"].iloc[-VOLUME_LOOKBACK:-1].mean())
    return {
        "close": close,
        "prev_close": float(frame["Close"].iloc[-2]),
        "high": float(last["High"]),
        "low": float(last["Low"]),
        "rsi_wilder": float(last["RSI14"]),
        "atr14": atr,
        "atr_pct": atr / close * 100,
        "close_loc_pct": close_location_pct(frame),
        "vol_ratio": float(last["Volume"]) / average_volume if average_volume else float("nan"),
        "sma20": float(frame["Close"].tail(20).mean()),
        "sma50": float(frame["Close"].tail(50).mean()),
        "sma100": float(frame["Close"].tail(100).mean()),
        "ema200": float(frame["Close"].ewm(span=200, adjust=False).mean().iloc[-1]),
        "low6m": float(frame["Low"].tail(SIX_MONTH_BARS).min()),
        "bars": int(len(frame)),
        "last_date": str(frame.index[-1].date()),
    }


def print_row(ticker: str, row: dict) -> None:
    print(f"{ticker:6} {row['close']:9.2f} {row['rsi_wilder']:7.1f} {row['atr14']:8.2f} "
          f"{row['atr_pct']:6.2f} {row['close_loc_pct']:8.1f} {row['vol_ratio']:5.2f} "
          f"{row['sma20']:9.2f} {row['sma50']:9.2f} {row['sma100']:9.2f} "
          f"{row['ema200']:9.2f} {row['low6m']:9.2f}")


def main() -> int:
    raw = yf.download(WATCH, period=HISTORY, interval="1d", progress=False,
                      auto_adjust=False, group_by="ticker", threads=True)
    if raw is None or raw.empty:
        print("FETCH FAILED: empty OHLCV frame", file=sys.stderr)
        return 1

    snapshot = {}
    print(f"{'TICKER':6} {'CLOSE':>9} {'RSI(W)':>7} {'ATR14':>8} {'ATR%':>6} "
          f"{'closeLoc':>8} {'vol':>5} {'SMA20':>9} {'SMA50':>9} {'SMA100':>9} "
          f"{'EMA200':>9} {'6mLow':>9}")
    for ticker in WATCH:
        frame = extract_frame(raw, ticker)
        row = describe_ticker(ticker, frame) if frame is not None else None
        if row is None:
            continue
        snapshot[ticker] = row
        print_row(ticker, row)

    with open(OUTPUT_PATH, "w") as handle:
        json.dump(snapshot, handle, indent=1)
    print(f"\nsaved -> {OUTPUT_PATH}")

    if "SPY" in snapshot:
        spy = snapshot["SPY"]
        needed_pct = (spy["sma20"] / spy["close"] - 1) * 100
        print(f"\nSPY gate: close {spy['close']:.2f} RSI(W) {spy['rsi_wilder']:.1f} "
              f"ATR {spy['atr14']:.2f} sma20 {spy['sma20']:.2f} "
              f"needs {needed_pct:+.2f}% to SMA20")
    return 0


if __name__ == "__main__":
    sys.exit(main())
