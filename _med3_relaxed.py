#!/usr/bin/env python3
"""Wider-state base rates and drawdown depth distribution for the Medallion view.

Relaxed state covers the exact reported readings: DD -7%..-12%, close below
SMA100, RSI 40-50. Also reports the SPY drawdown-trough distribution (how often
-8% becomes -20%) and the forward-return overlap check between SPY and VXUS.
"""
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
from medallion_pullback_study import build_features, fetch_daily_bars  # noqa: E402

EPISODE_GAP_DAYS = 40


def episode_entries(index: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """First qualifying day of each cluster."""
    if len(index) == 0:
        return index
    gap_days = np.diff(index.to_numpy()) / np.timedelta64(1, "D")
    return pd.DatetimeIndex(index[np.concatenate(([True], gap_days > EPISODE_GAP_DAYS))])


def describe_episodes(frame: pd.DataFrame, mask: pd.Series, label: str) -> None:
    entries = episode_entries(frame.index[mask])
    if len(entries) < 4:
        print(f"{label}: episodes={len(entries)} (too small)")
        return
    print(f"\n{label}: episodes={len(entries)}")
    for horizon in ("forward63", "forward126"):
        values = frame.loc[entries, horizon].dropna()
        if len(values) < 4:
            continue
        error = values.std() / np.sqrt(len(values))
        print(f"   {horizon[-3:]}d mean={values.mean()*100:+.2f}% med={values.median()*100:+.2f}% "
              f"pos={(values > 0).mean()*100:.0f}% t={values.mean()/error:+.2f} "
              f"p10={values.quantile(.1)*100:+.1f} p90={values.quantile(.9)*100:+.1f}")
    depths = frame.loc[entries, "min63"].dropna()
    if len(depths) > 3:
        print(f"   depth 63d: P(<=-5%)={(depths <= -0.05).mean()*100:.0f}% "
              f"P(<=-10%)={(depths <= -0.10).mean()*100:.0f}% median={depths.median()*100:+.1f}%")


def trough_distribution(frame: pd.DataFrame) -> None:
    """How deep does a -8% drawdown go before the 252d high is reclaimed?"""
    close = frame["close"].to_numpy()
    highs = frame["high252"].to_numpy()
    troughs = []
    index = 0
    while index < len(close) - 252:
        if close[index] / highs[index] - 1.0 <= -0.08:
            # walk forward until a new 252d high or 504 sessions pass
            end = min(index + 504, len(close) - 1)
            window = close[index:end]
            troughs.append(window.min() / highs[index] - 1.0)
            index = end
        else:
            index += 1
    values = np.array(troughs)
    if len(values) < 5:
        return
    print(f"\nSPY -8% drawdown episodes n={len(values)}: "
          f"median trough={np.median(values)*100:+.1f}% "
          f"P(<=-15%)={np.mean(values <= -0.15)*100:.0f}% "
          f"P(<=-20%)={np.mean(values <= -0.20)*100:.0f}% "
          f"P(<=-30%)={np.mean(values <= -0.30)*100:.0f}%")


def main() -> int:
    spy = fetch_daily_bars("SPY", "1993-01-01")
    vxus = fetch_daily_bars("VXUS", "2011-01-01")
    for ticker, bars in (("SPY", spy), ("VXUS", vxus)):
        if bars is None:
            continue
        frame = build_features(bars)
        frame["dd"] = frame["close"] / frame["high252"] - 1.0
        core = ((frame["dd"].between(-0.12, -0.07))
                & (frame["close"] < frame["sma100"])
                & (frame["rsi"].between(40, 50)))
        describe_episodes(frame, core, f"{ticker} relaxed state DD -7..-12%, below SMA100, RSI 40-50")
        if ticker == "SPY":
            trough_distribution(frame)
    return 0


if __name__ == "__main__":
    sys.exit(main())
