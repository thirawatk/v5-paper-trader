"""Build per-ticker context (last 6 daily bars, ATR, volume profile) for the 3-expert panel.

Writes /root/.hermes/profiles/trader/scripts/_scan16_vp.json for the requested tickers.
Data source: yfinance daily bars (history only; live chain is TradingView in monitor_entries.py).
"""
import json
import sys

import numpy as np
import yfinance as yf

TICKERS = ["ENR", "EPAM", "CHD", "POOL", "CAH", "RYAN", "EXR", "HAYW", "LLY", "SIGI", "SPY"]
OUT_PATH = "/root/.hermes/profiles/trader/scripts/_scan16_vp.json"


def volume_profile(high: np.ndarray, low: np.ndarray, vol: np.ndarray) -> dict:
    """Return 3-month POC and 70% value area from a 24-bin volume histogram."""
    mid = (high + low) / 2.0
    hist, edges = np.histogram(mid, bins=24, weights=vol)
    poc_idx = int(hist.argmax())
    order = np.argsort(hist)[::-1]
    cumulative = 0.0
    total = float(hist.sum())
    selected = []
    for i in order:
        selected.append(int(i))
        cumulative += float(hist[i])
        if cumulative >= 0.7 * total:
            break
    return {
        "poc3m": round(float((edges[poc_idx] + edges[poc_idx + 1]) / 2), 2),
        "va_low": round(float(min(edges[i] for i in selected)), 2),
        "va_high": round(float(max(edges[i + 1] for i in selected)), 2),
    }


def ticker_context(ticker: str) -> dict:
    """Return price, volume and volume-profile context for one ticker."""
    df = yf.Ticker(ticker).history(period="3mo", interval="1d").dropna()
    if df.empty:
        raise ValueError(f"{ticker}: empty history")
    df.index = df.index.tz_localize(None)
    last = df.iloc[-1]
    atr = (df["High"] - df["Low"]).rolling(14).mean().iloc[-1]
    avg_vol_20 = df["Volume"].iloc[-21:-1].mean()
    ctx = {
        "last_date": str(df.index[-1].date()),
        "close": round(float(last["Close"]), 2),
        "open": round(float(last["Open"]), 2),
        "high": round(float(last["High"]), 2),
        "low": round(float(last["Low"]), 2),
        "vol": int(last["Volume"]),
        "vol_avg20": int(avg_vol_20),
        "vol_ratio": round(float(last["Volume"]) / float(avg_vol_20), 2),
        "atr14": round(float(atr), 2),
        "low20": round(float(df["Low"].iloc[-20:].min()), 2),
        "high20": round(float(df["High"].iloc[-20:].max()), 2),
        "low10": round(float(df["Low"].iloc[-10:].min()), 2),
        "high10": round(float(df["High"].iloc[-10:].max()), 2),
        "low5": round(float(df["Low"].iloc[-5:].min()), 2),
        "high5": round(float(df["High"].iloc[-5:].max()), 2),
        "bars6": [
            {
                "d": str(idx.date()),
                "o": round(float(row["Open"]), 2),
                "h": round(float(row["High"]), 2),
                "l": round(float(row["Low"]), 2),
                "c": round(float(row["Close"]), 2),
                "v": int(row["Volume"]),
                "pos": round(
                    (float(row["Close"]) - float(row["Low"]))
                    / max(float(row["High"]) - float(row["Low"]), 0.01),
                    2,
                ),
            }
            for idx, row in df.iloc[-6:].iterrows()
        ],
    }
    ctx.update(
        volume_profile(
            df["High"].to_numpy(), df["Low"].to_numpy(), df["Volume"].to_numpy()
        )
    )
    return ctx


def main() -> None:
    out = {}
    for ticker in TICKERS:
        try:
            out[ticker] = ticker_context(ticker)
        except Exception as exc:  # keep partial results; report the failure
            print(f"{ticker} ERR {exc}", file=sys.stderr)
    with open(OUT_PATH, "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
