#!/usr/bin/env python3
"""Effective-bet measurement for the 22 Dec 2026 intraday selloff.

Confirms whether the board-wide drawdown is one factor (semis/index beta) or
several independent bets, by measuring 10-session pairwise correlations from
overlapping daily returns.
"""
import numpy as np
import yfinance as yf

BOARD = ["SPY", "GOOG", "AMZN", "MRVL", "ACMR", "AMKR", "MKSI", "CRWV",
         "FBK", "RDDT", "GEV", "NVDA", "ON", "DXPE"]


def returns_matrix(tickers: list[str], sessions: int = 11):
    """Return a (sessions-1) x len(tickers) array of daily percentage returns."""
    data = yf.download(tickers, period="2mo", interval="1d",
                       progress=False, auto_adjust=False)["Close"]
    data = data.dropna().tail(sessions)
    returns = data.pct_change().dropna()
    return returns


def main() -> None:
    returns = returns_matrix(BOARD)
    corr = returns.corr()

    spy_ranked = corr["SPY"].drop("SPY").sort_values(ascending=False)
    print("Correlation to SPY (10-session daily returns, measured):")
    for ticker, value in spy_ranked.items():
        print(f"  {ticker:<6} {value:+.3f}")

    semis = [t for t in ["MRVL", "ACMR", "AMKR", "MKSI", "NVDA", "ON"] if t in corr]
    block = corr.loc[semis, semis].values
    off_diagonal = block[np.triu_indices_from(block, k=1)]
    print(f"\nSemis block mean pairwise rho: {off_diagonal.mean():+.3f}"
          f"  (min {off_diagonal.min():+.3f}, max {off_diagonal.max():+.3f})")
    print("\nFull correlation matrix (2dp):")
    print(corr.round(2).to_string())


if __name__ == "__main__":
    main()
