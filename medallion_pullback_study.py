#!/usr/bin/env python3
"""Conditional forward-return study for two pullback setups.

Setup A (VOO-like): shallow pullback hugging SMA100 from below, RSI high-40s,
price above SMA200. Setup B (VXUS-like): 5%+ pullback from the 63-day high,
still above EMA200, with SMA50 above SMA200.

Every reported cell carries its own sample size; cells under 30 are flagged.
"""
import sys
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

MIN_TRUSTWORTHY_SAMPLE = 30
FORWARD_HORIZONS = (21, 63, 126)
RISK_HORIZONS = (21, 63)
RSI_WINDOW = 14
SMA_WINDOWS = (50, 100, 200)
LOOKBACK_HIGH = 63
FURTHER_DRAWDOWN = -0.05


# ---------------------------------------------------------------- data boundary
def fetch_daily_bars(ticker: str, start: str):
    """Return an OHLCV frame from Yahoo, or None if the download yields nothing."""
    import yfinance as yf

    frame = yf.download(ticker, start=start, progress=False,
                        auto_adjust=True, threads=False)
    if frame is None or frame.empty:
        return None
    if isinstance(frame.columns, pd.MultiIndex):
        frame.columns = frame.columns.get_level_values(0)
    return frame[["Open", "High", "Low", "Close", "Volume"]].dropna()


# ------------------------------------------------------------------- indicators
def wilder_rsi(close: pd.Series, window: int = RSI_WINDOW) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / window, adjust=False).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / window, adjust=False).mean()
    relative_strength = gain / loss.replace(0, np.nan)
    return 100 - 100 / (1 + relative_strength)


def forward_min_close(close: pd.Series, horizon: int) -> pd.Series:
    """Lowest close over the following `horizon` sessions, as a return vs today."""
    values = close.to_numpy()
    lows = np.full(len(values), np.nan)
    for index in range(len(values) - horizon):
        window = values[index + 1:index + 1 + horizon]
        if len(window):
            lows[index] = window.min()
    return pd.Series(lows / values - 1.0, index=close.index)


def build_features(bars: pd.DataFrame) -> pd.DataFrame:
    close = bars["Close"]
    features = pd.DataFrame(index=bars.index)
    features["close"] = close
    features["rsi"] = wilder_rsi(close)
    for window in SMA_WINDOWS:
        features[f"sma{window}"] = close.rolling(window).mean()
    features["ema200"] = close.ewm(span=200, adjust=False).mean()
    features["high63"] = close.rolling(LOOKBACK_HIGH).max()
    features["high252"] = close.rolling(252).max()
    for horizon in FORWARD_HORIZONS:
        features[f"forward{horizon}"] = close.shift(-horizon) / close - 1.0
    for horizon in RISK_HORIZONS:
        features[f"min{horizon}"] = forward_min_close(close, horizon)
    return features


# -------------------------------------------------------------------- statistics
def horizon_stats(returns: pd.Series) -> dict:
    sample = returns.dropna()
    if len(sample) < 3:
        return {}
    mean = sample.mean()
    stdev = sample.std(ddof=1)
    return {
        "n": len(sample),
        "mean_pct": mean * 100,
        "median_pct": sample.median() * 100,
        "positive_pct": (sample > 0).mean() * 100,
        "t_stat": mean / (stdev / np.sqrt(len(sample))) if stdev > 0 else float("nan"),
        "p10_pct": sample.quantile(0.10) * 100,
        "p90_pct": sample.quantile(0.90) * 100,
    }


def summarise(selection: pd.DataFrame) -> dict:
    result = {"n": len(selection), "horizons": {}}
    if selection.empty:
        return result
    for horizon in FORWARD_HORIZONS:
        result["horizons"][horizon] = horizon_stats(selection[f"forward{horizon}"])
    result["further_5pct"] = {
        horizon: float((selection[f"min{horizon}"].dropna() <= FURTHER_DRAWDOWN).mean() * 100)
        for horizon in RISK_HORIZONS
        if selection[f"min{horizon}"].notna().any()
    }
    return result


def print_summary(result: dict, label: str) -> None:
    if result["n"] == 0:
        print(f"{label}: n=0 (no occurrences)")
        return
    print(f"{label}: n={result['n']}")
    for horizon, cell in result["horizons"].items():
        if not cell:
            continue
        caution = "  [n<30: treat as anecdote]" if cell["n"] < MIN_TRUSTWORTHY_SAMPLE else ""
        print(f"   {horizon}d: n={cell['n']} mean={cell['mean_pct']:+.2f}% "
              f"med={cell['median_pct']:+.2f}% pos={cell['positive_pct']:.0f}% "
              f"t={cell['t_stat']:+.2f} p10={cell['p10_pct']:+.1f} "
              f"p90={cell['p90_pct']:+.1f}{caution}")
    risk = result["further_5pct"]
    if risk:
        detail = " | ".join(f"{h}d={v:.0f}%" for h, v in risk.items())
        print(f"   false-signal risk, close -5% or worse afterwards: {detail}")


def print_regime_split(selection: pd.DataFrame, label: str) -> None:
    """Sanity check that the edge is not one-era-only (Medallion multiple-regime rule)."""
    if len(selection) < 20:
        return
    eras = pd.cut(selection.index.year, [1990, 2007, 2012, 2018, 2022, 2027])
    for era, block in selection.groupby(eras, observed=True):
        sample = block["forward63"].dropna()
        if len(sample) < 5:
            continue
        print(f"   era {era}: n={len(sample)} 63d mean={sample.mean() * 100:+.2f}% "
              f"pos={(sample > 0).mean() * 100:.0f}%")


def print_baseline(features: pd.DataFrame, ticker: str) -> None:
    sample = features["forward63"].dropna()
    print(f"{ticker} unconditional baseline: n={len(sample)} "
          f"63d mean={sample.mean() * 100:+.2f}% med={sample.median() * 100:+.2f}% "
          f"pos={(sample > 0).mean() * 100:.0f}%")


# ------------------------------------------------------------------- study driver
def run_study(ticker: str, start: str, setups: dict, split_regimes: bool = False) -> None:
    bars = fetch_daily_bars(ticker, start)
    if bars is None:
        print(f"\n{ticker}: DOWNLOAD FAILED (no data returned)")
        return
    features = build_features(bars)
    print(f"\n=== {ticker}: {len(features)} bars "
          f"{features.index[0].date()} .. {features.index[-1].date()} ===")
    print_baseline(features, ticker)
    for label, condition in setups.items():
        selection = features[condition(features)]
        print("")
        print_summary(summarise(selection), f"{ticker} {label}")
        if split_regimes:
            print_regime_split(selection, label)


# ------------------------------------------------------------------------ setups
def trend_intact(f: pd.DataFrame) -> pd.Series:
    return (f["close"] > f["sma200"]) & (f["sma50"] > f["sma200"])


def distance_to_sma100(f: pd.DataFrame) -> pd.Series:
    return f["close"] / f["sma100"] - 1.0


def distance_to_high(f: pd.DataFrame, column: str) -> pd.Series:
    return f["close"] / f[column] - 1.0


SETUP_A = {
    "A1 rsi<50, -0.5%..-5% vs SMA100, above SMA200":
        lambda f: trend_intact(f) & (f["rsi"] < 50)
                  & distance_to_sma100(f).between(-0.05, -0.005),
    "A2 rsi 45-52, within 1% of SMA100, above SMA200":
        lambda f: trend_intact(f) & f["rsi"].between(45, 52)
                  & (distance_to_sma100(f).abs() <= 0.01),
    "A3 rsi<50, -2%..0% vs SMA100, above SMA200":
        lambda f: trend_intact(f) & (f["rsi"] < 50)
                  & distance_to_sma100(f).between(-0.02, 0.0),
    "A0 control: rsi<50 and above SMA200 only":
        lambda f: trend_intact(f) & (f["rsi"] < 50),
}

SETUP_B = {
    "B1 -5% from 63d high, above EMA200, SMA50>SMA200":
        lambda f: trend_intact(f) & (distance_to_high(f, "high63") <= -0.05)
                  & (f["close"] > f["ema200"]),
    "B2 -5% from 63d high, above EMA200, below SMA100":
        lambda f: (distance_to_high(f, "high63") <= -0.05) & (f["close"] > f["ema200"])
                  & (f["close"] < f["sma100"]),
    "B3 -5% from 252d high, above EMA200, SMA50>SMA200":
        lambda f: trend_intact(f) & (distance_to_high(f, "high252") <= -0.05)
                  & (f["close"] > f["ema200"]),
    "B0 control: -5% from 63d high and above EMA200":
        lambda f: (distance_to_high(f, "high63") <= -0.05) & (f["close"] > f["ema200"]),
    "B4 -8% from 63d high, above EMA200":
        lambda f: (distance_to_high(f, "high63") <= -0.08) & (f["close"] > f["ema200"]),
}


def main() -> int:
    run_study("SPY", "1993-01-01", SETUP_A, split_regimes=True)
    run_study("SPY", "1993-01-01", SETUP_B, split_regimes=True)
    run_study("VEU", "2007-01-01", SETUP_B, split_regimes=True)
    run_study("VXUS", "2011-01-01", SETUP_B)
    run_study("VXUS", "2011-01-01", SETUP_A)
    return 0


if __name__ == "__main__":
    sys.exit(main())
