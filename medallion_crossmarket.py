#!/usr/bin/env python3
"""Cross-market replication: does the setup carry information beyond index drift?

Medallion required a pattern to hold across markets, not just one. Each ticker
is compared against its own control (same trend filter, no pullback condition)
so the reported number is the pure pullback effect.
"""
import sys
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

from medallion_pullback_study import build_features, distance_to_sma100, fetch_daily_bars
from medallion_deoverlap import deoverlap, t_stat

HORIZON = 63
SPACING = 63

SHALLOW = {
    "SPY": ("1993-01-01", "US large cap"),
    "QQQ": ("1999-03-01", "US tech"),
    "DIA": ("1998-01-01", "US dow"),
    "IWM": ("2000-06-01", "US small cap"),
}
DEEP = {
    "VEU": ("2007-01-01", "dev ex-US"),
    "VXUS": ("2011-01-01", "total ex-US"),
    "EFA": ("2001-08-01", "EAFE"),
    "ACWX": ("2008-03-01", "ACWI ex-US"),
    "EWJ": ("1996-01-01", "Japan"),
}


def evaluate(ticker: str, start: str, condition) -> dict:
    bars = fetch_daily_bars(ticker, start)
    if bars is None:
        return {"ticker": ticker, "error": "no data"}
    features = build_features(bars)
    fired = features[condition(features)]
    clean = fired[f"forward{HORIZON}"].dropna()
    if len(clean) < 5:
        return {"ticker": ticker, "n": 0}
    thinned = clean.loc[deoverlap(features.index, clean.index, SPACING)]
    baseline = features[f"forward{HORIZON}"].dropna()
    return {
        "ticker": ticker,
        "n": len(thinned),
        "mean": thinned.mean() * 100,
        "pos": (thinned > 0).mean() * 100,
        "t": t_stat(thinned),
        "baseline": baseline.mean() * 100,
        "excess": thinned.mean() * 100 - baseline.mean() * 100,
    }


def shallow_condition(f: pd.DataFrame) -> pd.Series:
    return ((f["close"] > f["sma200"]) & (f["sma50"] > f["sma200"])
            & f["rsi"].between(45, 52) & (distance_to_sma100(f).abs() <= 0.01))


def deep_condition(f: pd.DataFrame) -> pd.Series:
    return ((f["close"] > f["ema200"]) & (f["close"] < f["sma100"])
            & (f["close"] / f["high63"] - 1.0 <= -0.05))


def print_block(title: str, definitions: dict, condition) -> None:
    print(f"\n### {title} (63d forward, de-overlapped, n_indep per market)")
    for ticker, (start, name) in definitions.items():
        try:
            result = evaluate(ticker, start, condition)
        except Exception as error:  # network or vendor hiccup on one ticker
            print(f"  {ticker:5s} {name:12s} ERROR {error}")
            continue
        if result.get("error"):
            print(f"  {ticker:5s} {name:12s} {result['error']}")
            continue
        if not result.get("n"):
            print(f"  {ticker:5s} {name:12s} n=0")
            continue
        flag = " [n<30]" if result["n"] < 30 else ""
        print(f"  {ticker:5s} {name:12s} n={result['n']:3d} mean={result['mean']:+.2f}% "
              f"pos={result['pos']:.0f}% t={result['t']:+.2f} "
              f"baseline={result['baseline']:+.2f}% excess={result['excess']:+.2f}%{flag}")


def main() -> int:
    print_block("SHALLOW: RSI 45-52 hugging SMA100, above SMA200", SHALLOW,
                shallow_condition)
    print_block("DEEP: -5% off 63d high, above EMA200, below SMA100", DEEP,
                deep_condition)
    return 0


if __name__ == "__main__":
    sys.exit(main())
