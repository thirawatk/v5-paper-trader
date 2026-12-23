#!/usr/bin/env python3
"""Intraday board check for the 21:30 ICT 22 Dec 2026 FAST-mode fire.

Confirms whether the move is a broad selloff or idiosyncratic, and measures
each core name's intraday range and close location against its 14-day ATR.
"""
import numpy as np
import yfinance as yf

CORE = ["SPY", "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN",
        "MRVL", "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM",
        "ITRN", "NVDA", "ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN",
        "VLO", "AVGO"]


def daily_bars(tickers: list[str]):
    """Fetch 3 months of daily OHLCV for the whole board in one call."""
    return yf.download(tickers, period="3mo", interval="1d",
                       progress=False, auto_adjust=False, group_by="ticker")


def wilder_atr(high, low, close, period: int = 14) -> float:
    """Return the latest Wilder-smoothed ATR over a full history window."""
    prev_close = close.shift(1)
    true_range = np.maximum(high - low,
                            np.maximum((high - prev_close).abs(),
                                       (low - prev_close).abs()))
    return float(true_range.ewm(alpha=1 / period, adjust=False).mean().iloc[-1])


def close_location(high: float, low: float, close: float) -> float:
    """Return where the close sits in the day's range, as a percentage."""
    return (close - low) / (high - low) * 100 if high > low else 50.0


def main() -> None:
    data = daily_bars(CORE)
    rows = []
    for ticker in CORE:
        try:
            frame = data[ticker] if len(CORE) > 1 else data
        except KeyError:
            continue
        high, low, close = frame["High"], frame["Low"], frame["Close"]
        if len(close.dropna()) < 20:
            continue
        atr = wilder_atr(high, low, close)
        price = float(close.iloc[-1])
        prev = float(close.iloc[-2])
        hi, lo = float(high.iloc[-1]), float(low.iloc[-1])
        rows.append({
            "ticker": ticker,
            "price": price,
            "prev": prev,
            "chg": (price / prev - 1) * 100,
            "atr": atr,
            "drop_atr": (prev - price) / atr if atr else 0.0,
            "loc": close_location(hi, lo, price),
            "vol": float(frame["Volume"].iloc[-1]),
        })

    print(f"{'ticker':<6}{'price':>10}{'prev':>10}{'chg%':>8}{'ATR':>8}"
          f"{'drop/ATR':>10}{'closeLoc':>10}{'vol':>8}")
    for r in sorted(rows, key=lambda x: x["chg"]):
        print(f"{r['ticker']:<6}{r['price']:>10.2f}{r['prev']:>10.2f}"
              f"{r['chg']:>8.2f}{r['atr']:>8.2f}{r['drop_atr']:>10.2f}"
              f"{r['loc']:>9.1f}%{r['vol'] / 1e6:>7.1f}M")

    losers = [r for r in rows if r["ticker"] != "SPY" and r["chg"] < 0]
    print(f"\nBreadth: {len(losers)}/{len(rows) - 1} core names red · "
          f"median chg {np.median([r['chg'] for r in losers]):.2f}%")
    deepest = sorted(rows, key=lambda x: x["drop_atr"], reverse=True)[:6]
    print("Deepest in ATR terms: " +
          ", ".join(f"{r['ticker']} {r['drop_atr']:.1f} ATR ({r['chg']:+.2f}%)"
                    for r in deepest))


if __name__ == "__main__":
    main()
