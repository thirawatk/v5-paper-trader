"""One-shot quote probe for the Entry Monitor FAST run (SPY/VIX/CRWD)."""
import sys

import yfinance as yf


def show(ticker: str, label: str | None = None) -> None:
    try:
        bars = yf.Ticker(ticker).history(period="5d", interval="1d").dropna()
        if len(bars) < 2:
            print(f"{ticker}: no data")
            return
        last, prev = bars.iloc[-1], bars.iloc[-2]
        chg = (last["Close"] / prev["Close"] - 1.0) * 100.0
        print(
            f"{label or ticker}: close={last['Close']:.2f} prev={prev['Close']:.2f} "
            f"chg={chg:+.2f}% vol={last['Volume']:.0f} date={bars.index[-1].date()}"
        )
    except Exception as exc:  # noqa: BLE001 - probe should never crash the run
        print(f"{ticker}: ERR {exc}")


for sym in ("SPY", "^VIX", "CRWD", "ZS", "AMZN", "NVDA"):
    show(sym)
