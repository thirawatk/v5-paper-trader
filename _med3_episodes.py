#!/usr/bin/env python3
"""True independent-episode count for the Medallion dip state.

Clusters the qualifying days into episodes (gap > 40 calendar days), then
reports one observation per episode (entry date) so the t-stat is not inflated
by overlapping daily windows.
"""
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
from medallion_pullback_study import build_features, fetch_daily_bars  # noqa: E402

EPISODE_GAP_DAYS = 40


def episode_entries(index: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """First day of each cluster of qualifying days.

    pandas stores nanosecond timestamps, so one calendar day is 86.4e12.
    """
    if len(index) == 0:
        return index
    gap_days = np.diff(index.to_numpy()) / np.timedelta64(1, "D")
    starts = np.concatenate(([True], gap_days > EPISODE_GAP_DAYS))
    return pd.DatetimeIndex(index[starts])


def episode_stats(frame: pd.DataFrame, mask: pd.Series, label: str) -> None:
    selected = frame[mask]
    entries = episode_entries(selected.index)
    print(f"\n{label}: days n={len(selected)} -> independent episodes={len(entries)}")
    if len(entries) < 5:
        return
    for horizon in ("forward63", "forward126"):
        values = frame.loc[entries, horizon]
        if values.notna().sum() < 5:
            continue
        values = values.dropna()
        error = values.std() / np.sqrt(len(values))
        t_stat = values.mean() / error if error > 0 else 0.0
        print(f"   {horizon[-3:]}d episodes n={len(values)} mean={values.mean()*100:+.2f}% "
              f"med={values.median()*100:+.2f}% pos={(values > 0).mean()*100:.0f}% "
              f"t={t_stat:+.2f} p10={values.quantile(.1)*100:+.1f} p90={values.quantile(.9)*100:+.1f}")
    depths = frame.loc[entries, "min63"].dropna()
    print(f"   depth 63d episodes: P(<=-5%)={(depths <= -0.05).mean()*100:.0f}% "
          f"P(<=-10%)={(depths <= -0.10).mean()*100:.0f}% median={depths.median()*100:+.1f}%")


def report(ticker: str, bars: pd.DataFrame) -> None:
    frame = build_features(bars)
    frame["drawdown"] = frame["close"] / frame["high252"] - 1.0
    print(f"\n=== {ticker}: {len(frame)} bars {frame.index[0].date()} .. {frame.index[-1].date()} ===")
    core = ((frame["drawdown"].between(-0.12, -0.08))
            & (frame["close"] < frame["sma100"])
            & (frame["rsi"].between(40, 50)))
    episode_stats(frame, core & (frame["close"] >= frame["ema200"]), f"{ticker} setup above EMA200 (VOO-like)")
    episode_stats(frame, core & (frame["close"] < frame["ema200"]), f"{ticker} setup below EMA200 (VXUS-like)")
    episode_stats(frame, frame["drawdown"].between(-0.12, -0.08), f"{ticker} control DD -8..-12% only")


def main() -> int:
    for ticker, start in (("SPY", "1993-01-01"), ("VXUS", "2011-01-01")):
        bars = fetch_daily_bars(ticker, start)
        if bars is not None:
            report(ticker, bars)
    return 0


if __name__ == "__main__":
    sys.exit(main())
