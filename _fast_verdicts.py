#!/usr/bin/env python3
"""Snapshot all monitor tickers using the monitor's own analysis + verdict logic."""

import json
import sys

from monitor_entries import TICKERS, analyze_ticker, get_verdict

SNAPSHOT_FIELDS = (
    "price",
    "chg_pct",
    "rsi14",
    "vol_ratio",
    "regime",
    "atr14",
    "sma20",
    "sma50",
    "verdict",
)


def snapshot(ticker: str) -> dict:
    """Return the monitor's own assessment for one ticker."""
    assessment = analyze_ticker(ticker)
    if not assessment:
        return {"ticker": ticker, "error": "no data"}

    row = {"ticker": ticker}
    for field in SNAPSHOT_FIELDS[:-1]:
        row[field] = assessment.get(field)
    row["verdict"] = get_verdict(assessment)
    return row


def main() -> int:
    rows = []
    for ticker in TICKERS:
        try:
            rows.append(snapshot(ticker))
        except Exception as exc:  # one bad feed must not kill the whole snapshot
            rows.append({"ticker": ticker, "error": f"{type(exc).__name__}: {exc}"})
        print(f"done {ticker}", file=sys.stderr, flush=True)

    print(json.dumps(rows, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
