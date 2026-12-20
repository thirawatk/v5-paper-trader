#!/usr/bin/env python3
"""Calibrate the false-signal rate: 63-day -5% drawdown odds on any random day
versus on a setup day. Without this baseline the raw percentage is meaningless.
"""
import sys
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

from medallion_pullback_study import build_features, distance_to_sma100, fetch_daily_bars

HORIZON = 63
DRAWDOWN = -0.05


def drawdown_rate(frame: pd.DataFrame, label: str) -> None:
    forward_min = frame[f"min{HORIZON}"].dropna()
    forward_ret = frame[f"forward{HORIZON}"].dropna()
    if forward_min.empty:
        print(f"{label}: no data")
        return
    print(f"{label}: n={len(forward_min)} any-day -5% odds={((forward_min <= DRAWDOWN).mean()) * 100:.0f}% "
          f"mean={forward_ret.mean() * 100:+.2f}% pos={(forward_ret > 0).mean() * 100:.0f}%")


def main() -> int:
    for ticker, start in (("SPY", "1993-01-01"), ("VXUS", "2011-01-01")):
        bars = fetch_daily_bars(ticker, start)
        if bars is None:
            print(f"{ticker}: DOWNLOAD FAILED")
            continue
        features = build_features(bars)
        print(f"\n--- {ticker} ---")
        drawdown_rate(features, "all days")
        uptrend = features[(features["close"] > features["sma200"])]
        drawdown_rate(uptrend, "days above SMA200 only")
        shallow = features[(features["close"] > features["sma200"])
                           & features["rsi"].between(45, 52)
                           & (distance_to_sma100(features).abs() <= 0.01)]
        drawdown_rate(shallow, "shallow-pullback setup days")
        deep = features[(features["close"] > features["ema200"])
                        & (features["close"] < features["sma100"])
                        & (features["close"] / features["high63"] - 1.0 <= -0.05)]
        drawdown_rate(deep, "deep-pullback setup days")
    return 0


if __name__ == "__main__":
    sys.exit(main())
