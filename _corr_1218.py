#!/usr/bin/env python3
"""Measure the pairwise 10-session return correlation matrix for the 18 Dec batch.

Panels have repeatedly asserted "it's all one SPY-beta bet" without computing it.
This measures it, then reports effective N so the desk counts bets rather than tickers.
"""
import sys

import numpy as np
import pandas as pd
import yfinance as yf

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
CORRELATION_TICKERS = ["SPY", "AVGO", "FBK", "ACMR", "GEV", "MKSI", "CRWV",
                       "MRVL", "AMZN", "NVDA", "TRMB", "EQIX", "GOOG", "RDDT"]
CORRELATION_WINDOW = 11  # 11 closes -> 10 returns


def load_returns() -> pd.DataFrame:
    raw = yf.download(CORRELATION_TICKERS, period="3mo", interval="1d",
                      progress=False, auto_adjust=False, group_by="ticker",
                      threads=True)
    closes = {}
    for ticker in CORRELATION_TICKERS:
        if isinstance(raw.columns, pd.MultiIndex):
            if ticker not in raw.columns.get_level_values(0):
                continue
            series = raw[ticker]["Close"].dropna()
        else:
            series = raw["Close"].dropna()
        closes[ticker] = series
    frame = pd.DataFrame(closes)
    returns = frame.pct_change().dropna()
    return returns.tail(CORRELATION_WINDOW)


def report_pairwise(returns: pd.DataFrame) -> None:
    window = returns
    matrix = window.corr()
    print("=== 10-SESSION RETURN CORRELATIONS vs SPY ===")
    spy_corrs = matrix["SPY"].drop("SPY").sort_values(ascending=False)
    for ticker, value in spy_corrs.items():
        print(f"SPY ~ {ticker:5} {value:+.3f}")
    print("\n=== SAME-COMPLEX PAIRS ===")
    for left, right in [("ACMR", "CRWV"), ("ACMR", "AMKR"), ("CRWV", "MRVL"),
                        ("NVDU", "NVDA"), ("AVGO", "SPY"), ("AVGO", "CRWV")]:
        if left in matrix.index and right in matrix.columns:
            print(f"{left:5} ~ {right:5} {matrix.loc[left, right]:+.3f}")

    eigenvalues = np.linalg.eigvalsh(matrix.drop(index="SPY", errors="ignore")
                                     .drop(columns="SPY", errors="ignore").values)
    effective_n = float(eigenvalues.sum() ** 2 / (eigenvalues ** 2).sum())
    print(f"\n=== EFFECTIVE N (excluding SPY) ===")
    print(f"eigenvalues: {np.round(eigenvalues[::-1], 2)}")
    print(f"N_eff (sum^2 / sum_sq) = {effective_n:.2f} of {len(eigenvalues)} names")


def main() -> int:
    returns = load_returns()
    if returns.empty or len(returns) < 6:
        print("CORRELATION FAILED: insufficient overlapping returns", file=sys.stderr)
        return 1
    print(f"return window: {returns.index[0].date()} -> {returns.index[-1].date()} "
          f"({len(returns)} returns)\n")
    report_pairwise(returns)
    return 0


if __name__ == "__main__":
    sys.exit(main())
