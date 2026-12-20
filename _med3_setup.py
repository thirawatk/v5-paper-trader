#!/usr/bin/env python3
"""Exact-state base rates for the VOO/VXUS dip setup (Medallion view).

State matched: drawdown -8%..-12% from the 252-day high, close below SMA100,
RSI 40-50. Splits on close above/below EMA200 so the VOO (above) and VXUS
(below) configurations are each measured, with the opposite side as control.
"""
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
from medallion_pullback_study import build_features, fetch_daily_bars  # noqa: E402


def count_episodes(index) -> int:
    """Independent clusters: a new episode starts after a >40-calendar-day gap."""
    if len(index) == 0:
        return 0
    gaps = np.diff(index.asi8) / pd.Timedelta(days=1).value
    return 1 + int((gaps > 40).sum())


def describe(frame: pd.DataFrame, mask: pd.Series, label: str) -> None:
    selected = frame[mask]
    if len(selected) < 10:
        print(f"{label}: n={len(selected)} (too small)")
        return
    print(f"\n{label}: n={len(selected)}  independent episodes~{count_episodes(selected.index)}")
    for horizon in ("63", "126", "252"):
        column = f"forward{horizon}"
        if column not in frame:
            continue
        values = selected[column].dropna()
        if len(values) < 10:
            continue
        error = values.std() / np.sqrt(len(values))
        t_stat = values.mean() / error if error > 0 else 0.0
        print(f"   {horizon}d n={len(values)} mean={values.mean()*100:+.2f}% "
              f"med={values.median()*100:+.2f}% pos={(values > 0).mean()*100:.0f}% "
              f"t={t_stat:+.2f} p10={values.quantile(.1)*100:+.1f} p90={values.quantile(.9)*100:+.1f}")
    for horizon in ("63", "126"):
        column = f"min{horizon}"
        if column not in frame:
            continue
        depths = selected[column].dropna()
        if len(depths) > 10:
            print(f"   depth {horizon}d: P(<=-5%)={(depths <= -0.05).mean()*100:.0f}% "
                  f"P(<=-10%)={(depths <= -0.10).mean()*100:.0f}% median={depths.median()*100:+.1f}%")


def report(ticker: str, bars: pd.DataFrame) -> None:
    frame = build_features(bars)
    frame["drawdown"] = frame["close"] / frame["high252"] - 1.0
    print(f"\n=== {ticker}: {len(frame)} bars {frame.index[0].date()} .. {frame.index[-1].date()} ===")
    core = ((frame["drawdown"].between(-0.12, -0.08))
            & (frame["close"] < frame["sma100"])
            & (frame["rsi"].between(40, 50)))
    describe(frame, core & (frame["close"] >= frame["ema200"]), f"{ticker} setup: above EMA200 (VOO-like)")
    describe(frame, core & (frame["close"] < frame["ema200"]), f"{ticker} setup: below EMA200 (VXUS-like)")
    describe(frame, frame["drawdown"].between(-0.12, -0.08), f"{ticker} control: DD -8..-12% only")
    describe(frame, frame["forward126"].notna(), f"{ticker} unconditional baseline (126d)")


def main() -> int:
    for ticker, start in (("SPY", "1993-01-01"), ("VXUS", "2011-01-01")):
        bars = fetch_daily_bars(ticker, start)
        if bars is None:
            print(ticker, "download failed")
            continue
        report(ticker, bars)
    return 0


if __name__ == "__main__":
    sys.exit(main())
