#!/usr/bin/env python3
"""
V5 Entry-Gate Sweep — MIN_CONFLUENCE 4.0 / 4.5 / 5.0
=====================================================
Same data, same rules, one variable changed at a time.
Reuses the exact scoring logic from v5_backtest_exact.py.
Reports the walk-forward TEST period (out-of-sample) plus the full period.

Usage: python3 v5_gate_sweep.py [--test-only]
"""

import warnings
warnings.filterwarnings("ignore")
import json, sys, time
import numpy as np
import pandas as pd
import yfinance as yf

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
import v5_backtest_exact as bt

THRESHOLDS = [4.0, 4.5, 5.0]
OUT = "/root/.hermes/profiles/trader/scripts/v5_gate_sweep_results.json"


def load_all():
    tickers = bt.load_tickers(bt.SP500_FILE)
    print(f"[1] Loading {len(tickers)} S&P 500 stocks (5y)...", flush=True)
    all_data = {}
    for i in range(0, len(tickers), 50):
        batch = tickers[i:i + 50]
        try:
            data = yf.download(" ".join(batch), period="5y", progress=False,
                               group_by="ticker", threads=True)
            if len(batch) == 1:
                df = data.copy()
                if not df.empty and len(df) > 250:
                    df.columns = df.columns.str.lower()
                    all_data[batch[0]] = df
            else:
                for sym in batch:
                    try:
                        df = data[sym].dropna(how="all")
                        if not df.empty and len(df) > 250:
                            df.columns = df.columns.str.lower()
                            all_data[sym] = df
                    except Exception:
                        pass
        except Exception as e:
            print(f"  batch error: {e}", flush=True)
        print(f"  loaded {len(all_data)}", flush=True)

    vix_data = yf.download("^VIX", period="5y", progress=False)
    if hasattr(vix_data.columns, "levels"):
        vix_series = vix_data.iloc[:, 0]
    else:
        vix_series = vix_data["Close"]

    print("[2] Computing indicators...", flush=True)
    for sym, df in all_data.items():
        df["ATR"] = bt.compute_atr(df)
        df["EMA50"] = df["close"].ewm(span=50, adjust=False).mean()
        df["EMA200"] = df["close"].ewm(span=200, adjust=False).mean()
        df["VWAP"], df["VWAP_Upper"], df["VWAP_Lower"] = bt.compute_vwap_bands(df)
        df["OBV"] = bt.compute_obv(df)
        df["CMF"] = bt.compute_cmf(df)
        df["MFI"] = bt.compute_mfi(df)
        df["VP_Quality"] = bt.compute_vp_quality(df)
        df["MOM"] = (df["close"] - df["close"].shift(10)) / df["close"].shift(10) * 100

    all_dates = set()
    for df in all_data.values():
        all_dates.update(df.index)
    timeline = sorted(all_dates)
    return all_data, vix_series, timeline


def main():
    t0 = time.time()
    all_data, vix_series, timeline = load_all()
    warmup = 300
    total_bars = len(timeline) - warmup
    test_start = warmup + int(total_bars * 0.6)
    test_years = (timeline[-5] - timeline[test_start]).days / 365
    full_years = (timeline[-5] - timeline[warmup]).days / 365
    print(f"[3] Test window {timeline[test_start].date()} -> {timeline[-5].date()} "
          f"({test_years:.1f}y), full {full_years:.1f}y", flush=True)

    results = []
    test_only = "--test-only" in sys.argv
    for thr in THRESHOLDS:
        bt.MIN_CONFLUENCE = thr
        print(f"\n=== MIN_CONFLUENCE {thr} ===", flush=True)
        cap, trades, eq, mdd = bt.run_backtest(
            all_data, vix_series, timeline, test_start, len(timeline) - 5, f"WF-{thr}")
        m = bt.compute_metrics(trades, cap, test_years, f"WF-{thr}")
        m["max_dd_pct"] = round(mdd, 1)
        m["threshold"] = thr
        m["window"] = "walk-forward-test"
        results.append(m)
        print(json.dumps(m, indent=2), flush=True)

        if not test_only:
            cap_f, trades_f, eq_f, mdd_f = bt.run_backtest(
                all_data, vix_series, timeline, warmup, len(timeline) - 5, f"FULL-{thr}")
            mf = bt.compute_metrics(trades_f, cap_f, full_years, f"FULL-{thr}")
            mf["max_dd_pct"] = round(mdd_f, 1)
            mf["threshold"] = thr
            mf["window"] = "full-period"
            results.append(mf)
            print(json.dumps(mf, indent=2), flush=True)

    with open(OUT, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {OUT} | elapsed {time.time()-t0:.0f}s", flush=True)

    # compact comparison
    print("\nthr | window | trades | win% | avgR | expectancy | PF | return% | maxDD%")
    for r in results:
        print(f"{r['threshold']} | {r['window'][:9]:9s} | {r['trades']:5d} | "
              f"{r['win_rate']:5.1f} | {r['avg_r']:+.3f} | {r['expectancy_r']:+.3f} | "
              f"{r['profit_factor']:5.2f} | {r['total_return_pct']:+7.2f} | {r['max_dd_pct']:5.1f}")


if __name__ == "__main__":
    main()
