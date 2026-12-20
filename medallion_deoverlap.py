#!/usr/bin/env python3
"""De-overlapped event study for the two pullback setups.

Daily signals with 63-day forward windows overlap ~63x, which inflates naive
t-statistics. This version keeps one event per horizon-spaced window and also
subtracts the same-era unconditional drift, so the reported edge is excess
return rather than beta.
"""
import sys
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

from medallion_pullback_study import (
    FORWARD_HORIZONS, FURTHER_DRAWDOWN, MIN_TRUSTWORTHY_SAMPLE,
    build_features, distance_to_high, distance_to_sma100, fetch_daily_bars,
    trend_intact,
)

ERA_EDGES = [1990, 2007, 2012, 2018, 2022, 2027]


def eras_of(index: pd.DatetimeIndex) -> pd.Series:
    """Bucket each date into a multi-year regime so drift can be measured per era."""
    return pd.Series(pd.cut(index.year, ERA_EDGES), index=index)


def deoverlap(trading_index: pd.DatetimeIndex,
              signal_dates: pd.DatetimeIndex,
              spacing: int) -> pd.DatetimeIndex:
    """Greedy thinning: keep a signal only `spacing` sessions after the last kept one.

    Spacing is measured in trading sessions on the full calendar, not on the
    thinned list, so dropped NaN rows cannot fake independence.
    """
    position_of = {date: position for position, date in enumerate(trading_index)}
    kept, last_position = [], -spacing
    for date in sorted(signal_dates, key=lambda d: position_of[d]):
        position = position_of[date]
        if position - last_position >= spacing:
            kept.append(date)
            last_position = position
    return pd.DatetimeIndex(kept)


def era_excess(returns: pd.Series, era_means: pd.Series, eras: pd.Series) -> pd.Series:
    """Forward return minus the same-era unconditional mean forward return."""
    aligned = era_means.reindex(eras.loc[returns.index]).to_numpy()
    return returns - aligned


def t_stat(sample: pd.Series) -> float:
    clean = sample.dropna()
    if len(clean) < 3:
        return float("nan")
    stdev = clean.std(ddof=1)
    return clean.mean() / (stdev / np.sqrt(len(clean))) if stdev > 0 else float("nan")


def report(features: pd.DataFrame, condition, label: str) -> None:
    eras = eras_of(features.index)
    fired = features[condition(features)]
    if fired.empty:
        print(f"{label}: n=0")
        return
    print(f"\n{label}")
    print(f"  raw firings={len(fired)}")
    for horizon in FORWARD_HORIZONS:
        column = f"forward{horizon}"
        clean = fired[column].dropna()
        if clean.empty:
            continue
        thinned = clean.loc[deoverlap(features.index, clean.index, horizon)]
        era_means = features.groupby(eras, observed=True)[column].mean()
        excess = era_excess(thinned, era_means, eras)
        risk = ""
        risk_column = f"min{horizon}"
        if risk_column in fired.columns:
            tail = fired.loc[thinned.index, risk_column].dropna()
            if len(tail):
                risk = f" further-5%-dd={(tail <= FURTHER_DRAWDOWN).mean() * 100:.0f}%"
        caution = " [n<30]" if len(thinned) < MIN_TRUSTWORTHY_SAMPLE else ""
        print(f"  {horizon}d: n_indep={len(thinned)} mean={thinned.mean() * 100:+.2f}% "
              f"med={thinned.median() * 100:+.2f}% pos={(thinned > 0).mean() * 100:.0f}% "
              f"excess={excess.mean() * 100:+.2f}% t={t_stat(thinned):+.2f}"
              f"{risk}{caution}")


SETUPS = {
    "A1 shallow dip below SMA100 (VOO-like, looser)":
        lambda f: trend_intact(f) & (f["rsi"] < 50)
                  & distance_to_sma100(f).between(-0.05, -0.005),
    "A2 hugging SMA100, RSI 45-52 (VOO exact match)":
        lambda f: trend_intact(f) & f["rsi"].between(45, 52)
                  & (distance_to_sma100(f).abs() <= 0.01),
    "A0 control RSI<50 above SMA200 (no SMA100 condition)":
        lambda f: trend_intact(f) & (f["rsi"] < 50),
    "B1 -5% off 63d high, above EMA200, SMA50>SMA200":
        lambda f: trend_intact(f) & (distance_to_high(f, "high63") <= -0.05)
                  & (f["close"] > f["ema200"]),
    "B2 -5% off 63d high, above EMA200, below SMA100 (VXUS exact match)":
        lambda f: (distance_to_high(f, "high63") <= -0.05) & (f["close"] > f["ema200"])
                  & (f["close"] < f["sma100"]),
    "B3 -5% off 252d high, above EMA200, SMA50>SMA200":
        lambda f: trend_intact(f) & (distance_to_high(f, "high252") <= -0.05)
                  & (f["close"] > f["ema200"]),
    "B0 control -5% off 63d high above EMA200 only":
        lambda f: (distance_to_high(f, "high63") <= -0.05) & (f["close"] > f["ema200"]),
}


def current_state(ticker: str, bars: pd.DataFrame) -> None:
    features = build_features(bars)
    row = features.iloc[-1]
    print(f"\n{ticker} state {features.index[-1].date()}: close={row['close']:.2f} "
          f"rsi={row['rsi']:.1f} dist_sma100={(row['close'] / row['sma100'] - 1) * 100:+.2f}% "
          f"dist_sma50={(row['close'] / row['sma50'] - 1) * 100:+.2f}% "
          f"above_ema200={row['close'] > row['ema200']} "
          f"off63dhigh={(row['close'] / row['high63'] - 1) * 100:+.2f}% "
          f"off252dhigh={(row['close'] / row['high252'] - 1) * 100:+.2f}%")


def main() -> int:
    for ticker, start in (("SPY", "1993-01-01"), ("VXUS", "2011-01-01"),
                          ("VEU", "2007-01-01")):
        bars = fetch_daily_bars(ticker, start)
        if bars is None:
            print(f"\n{ticker}: DOWNLOAD FAILED")
            continue
        features = build_features(bars)
        print(f"\n===== {ticker} {features.index[0].date()} .. {features.index[-1].date()} "
              f"({len(features)} bars) =====")
        current_state(ticker, bars)
        for label, condition in SETUPS.items():
            report(features, condition, f"{ticker} {label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
