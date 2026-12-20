"""Intraday probe: SPY regime gate + live quotes for the monitor universe.

Read-only. Supplies the extra columns the FAST-mode alert table needs (regime
gate state, volume ratio) without re-running the full monitor.
"""
import json

import yfinance as yf

# Core 18 + the stage-1 sleeve names currently listed in watchlist_extra.txt, plus SPY.
SYMBOLS = [
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
    "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
    "NOAH", "LMAT", "XPEL", "AVGO", "UAL", "DLB",
    "SPY",
]
OUTPUT_PATH = "/root/.hermes/profiles/trader/scripts/_fast_probe_1214_2130.json"
REGIME_GATE = 732.71
VOLUME_LOOKBACK = 20


def summarize_bar(symbol):
    """Return the last daily bar's close, percent change and volume ratio."""
    history = yf.Ticker(symbol).history(period="1mo", interval="1d", auto_adjust=False)
    if history.empty or len(history) < 2:
        return {"symbol": symbol, "error": "insufficient data"}

    last_close = float(history["Close"].iloc[-1])
    prior_close = float(history["Close"].iloc[-2])
    average_volume = float(history["Volume"].tail(VOLUME_LOOKBACK).mean())
    return {
        "symbol": symbol,
        "date": str(history.index[-1])[:10],
        "close": round(last_close, 2),
        "pct": round((last_close / prior_close - 1) * 100, 2) if prior_close else 0.0,
        "vol_ratio": round(float(history["Volume"].iloc[-1]) / average_volume, 2)
        if average_volume
        else 0.0,
    }


def describe_regime(spy_quote):
    """Evaluate the SPY gate that governs long-side risk for the whole book."""
    if "error" in spy_quote:
        return {"error": spy_quote["error"]}
    spy_close = spy_quote["close"]
    return {
        "spy_close": spy_close,
        "gate": REGIME_GATE,
        "pct_to_gate": round((REGIME_GATE / spy_close - 1) * 100, 2),
        "gate_open": spy_close > REGIME_GATE,
    }


def main():
    quotes = {symbol: summarize_bar(symbol) for symbol in SYMBOLS}
    quotes["_regime"] = describe_regime(quotes["SPY"])
    with open(OUTPUT_PATH, "w") as handle:
        json.dump(quotes, handle, indent=2)
    print(json.dumps(quotes["_regime"], indent=2))
    failed = [symbol for symbol, quote in quotes.items() if isinstance(quote, dict) and "error" in quote]
    print("failed:", failed or "none")


if __name__ == "__main__":
    main()
