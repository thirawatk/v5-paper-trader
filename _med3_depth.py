#!/usr/bin/env python3
"""Cleaner depth study: independent -8% drawdown episodes and what follows.

A drawdown episode opens on the first close at least 8% under the trailing
252-day high after a fresh high, and closes on the session that makes a new
252-day high. One row per episode: trough depth, sessions to trough, forward
252-day return from the opening day.
"""
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
from medallion_pullback_study import fetch_daily_bars  # noqa: E402

THRESHOLD = -0.08


def collect_episodes(close: pd.Series) -> pd.DataFrame:
    values = close.to_numpy()
    highs = pd.Series(values).rolling(252, min_periods=1).max().to_numpy()
    drawdown = values / highs - 1.0
    episodes = []
    index = 0
    while index < len(values):
        if drawdown[index] > THRESHOLD:
            index += 1
            continue
        # walk forward until a new 252d high ends the episode
        end = index
        while end < len(values) - 1 and not values[end] >= highs[end]:
            end += 1
        trough = drawdown[index:end + 1].min()
        episodes.append({
            "start": close.index[index],
            "trough": float(trough),
            "sessions_to_trough": int(np.argmin(drawdown[index:end + 1])),
            "sessions_to_high": end - index,
            "forward252": float(values[min(index + 252, len(values) - 1)] / values[index] - 1.0),
        })
        index = end + 1
    return pd.DataFrame(episodes)


def main() -> int:
    for ticker, start in (("SPY", "1993-01-01"), ("VXUS", "2011-01-01")):
        bars = fetch_daily_bars(ticker, start)
        if bars is None:
            continue
        close = bars["Close"]
        episodes = collect_episodes(close)
        years = (close.index[-1] - close.index[0]).days / 365.25
        print(f"\n=== {ticker} {close.index[0].date()}..{close.index[-1].date()} ({years:.1f}y) ===")
        print(f"independent -8% episodes: {len(episodes)} -> {len(episodes)/years:.2f} per year")
        if len(episodes) < 5:
            continue
        print(f"trough: median={episodes.trough.median()*100:+.1f}% p25={episodes.trough.quantile(.25)*100:+.1f}% "
              f"P(<=-15%)={(episodes.trough <= -0.15).mean()*100:.0f}% "
              f"P(<=-20%)={(episodes.trough <= -0.20).mean()*100:.0f}% "
              f"P(<=-30%)={(episodes.trough <= -0.30).mean()*100:.0f}%")
        print(f"sessions to trough: median={episodes.sessions_to_trough.median():.0f} "
              f"p75={episodes.sessions_to_trough.quantile(.75):.0f} "
              f"p90={episodes.sessions_to_trough.quantile(.90):.0f}")
        print(f"sessions to new high: median={episodes.sessions_to_high.median():.0f} "
              f"p75={episodes.sessions_to_high.quantile(.75):.0f}")
        fwd = episodes.forward252.dropna()
        print(f"forward 252d from first -8% day: n={len(fwd)} mean={fwd.mean()*100:+.2f}% "
              f"med={fwd.median()*100:+.2f}% pos={(fwd > 0).mean()*100:.0f}% "
              f"p10={fwd.quantile(.1)*100:+.1f}% p90={fwd.quantile(.9)*100:+.1f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
