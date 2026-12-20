#!/usr/bin/env python3
"""Read-only diagnostic: run V5's entry gate over a watchlist and show why each name passes or fails.

Prints the 13-factor composite, the volume ratio, and the binding constraint for every
ticker so the board can be compared against the 3-expert picks without touching state.
"""
import sys

import numpy as np
import pandas as pd
import yfinance as yf

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
import v5_paper_trader as v5

WATCHLIST = "/root/.hermes/profiles/trader/scripts/v5_stage1_watchlist_2026-11-24.txt"


def load_batch(tickers):
    data = yf.download(" ".join(tickers), period="1y", progress=False, group_by="ticker", threads=True)
    frames = {}
    for sym in tickers:
        try:
            frame = data[sym].dropna(how="all")
        except Exception:
            continue
        if len(frame) > 50:
            frame.columns = frame.columns.str.lower()
            frames[sym] = frame
    return frames


def describe(symbol, frame, vix_value):
    frame = frame.copy()
    frame["ATR"] = v5.compute_atr(frame)
    frame["EMA50"] = frame["close"].ewm(span=50, adjust=False).mean()
    frame["EMA200"] = frame["close"].ewm(span=200, adjust=False).mean()
    frame["VWAP"], frame["VWAP_Upper"], frame["VWAP_Lower"] = v5.compute_vwap_bands(frame)
    frame["OBV"] = v5.compute_obv(frame)
    frame["CMF"] = v5.compute_cmf(frame)
    frame["MFI"] = v5.compute_mfi(frame)
    frame["VP_Quality"] = v5.compute_vp_quality(frame)
    frame["MOM"] = (frame["close"] - frame["close"].shift(10)) / frame["close"].shift(10) * 100

    idx = len(frame) - 1
    score = v5.score_signal(frame, vix_value, idx)
    volume_ratio = float(frame["volume"].iloc[idx] / frame["volume"].iloc[max(0, idx - 20):idx].mean())
    composite = score["composite"]
    volume_ok = volume_ratio >= v5.VOLUME_FILTER
    score_ok = composite >= v5.MIN_CONFLUENCE
    if score_ok and volume_ok:
        verdict = "ENTRY"
    elif not score_ok and not volume_ok:
        verdict = "fails gate + volume"
    elif not score_ok:
        verdict = f"fails gate (needs {v5.MIN_CONFLUENCE})"
    else:
        verdict = f"fails volume (needs {v5.VOLUME_FILTER}x)"
    return {
        "ticker": symbol,
        "close": round(float(frame["close"].iloc[idx]), 2),
        "composite": round(composite, 2),
        "vol_ratio": round(volume_ratio, 2),
        "verdict": verdict,
    }


def main():
    tickers = v5.load_tickers(WATCHLIST)
    vix_value = v5.get_gf_vix() or 0.0
    print(f"VIX: {vix_value:.1f} | gate {v5.MIN_CONFLUENCE}/13 | volume >= {v5.VOLUME_FILTER}x\n")
    rows = [describe(symbol, frame, vix_value) for symbol, frame in load_batch(tickers).items()]
    board = pd.DataFrame(rows).sort_values("composite", ascending=False)
    print(board.to_string(index=False))
    passed = board[board.verdict == "ENTRY"]
    print(f"\npass: {len(passed)}/{len(board)}")


if __name__ == "__main__":
    main()
