"""Volatility snapshot for the 12 Nov 2026 entry-monitor panel.

Prints ATR(14), RSI(14), rolling lows/highs and average volume per ticker
so the Thorpe-edge expert can size stops without re-deriving prices by hand.
"""

import json

import yfinance as yf

TICKERS = ("ZS", "AMZN", "MKSI", "GEV", "FBK", "AMKR", "MRVL", "SPY")
ATR_WINDOW = 14
RSI_WINDOW = 14
SHORT_WINDOW = 5
MID_WINDOW = 10
LONG_WINDOW = 20
MIN_BARS = 60


def compute_atr(highs, lows, closes, window=ATR_WINDOW):
    true_ranges = []
    for i in range(1, len(closes)):
        true_ranges.append(
            max(
                highs.iloc[i] - lows.iloc[i],
                abs(highs.iloc[i] - closes.iloc[i - 1]),
                abs(lows.iloc[i] - closes.iloc[i - 1]),
            )
        )
    return sum(true_ranges[-window:]) / window


def compute_rsi(closes, window=RSI_WINDOW):
    changes = closes.diff()
    gains = changes.clip(lower=0).ewm(alpha=1 / window, adjust=False).mean()
    losses = (-changes.clip(upper=0)).ewm(alpha=1 / window, adjust=False).mean()
    if losses.iloc[-1] == 0:
        return 100.0
    relative_strength = gains.iloc[-1] / losses.iloc[-1]
    return 100 - 100 / (1 + relative_strength)


def describe(ticker, frame):
    highs, lows, closes, volumes = frame["High"], frame["Low"], frame["Close"], frame["Volume"]
    atr = float(compute_atr(highs, lows, closes))
    last_close = float(closes.iloc[-1])
    return {
        "close": round(last_close, 2),
        "date": str(frame.index[-1].date()),
        "atr14": round(atr, 2),
        "atr_pct": round(atr / last_close * 100, 1),
        "rsi14": round(float(compute_rsi(closes)), 1),
        "low5": round(float(lows.tail(SHORT_WINDOW).min()), 2),
        "low10": round(float(lows.tail(MID_WINDOW).min()), 2),
        "low20": round(float(lows.tail(LONG_WINDOW).min()), 2),
        "high10": round(float(highs.tail(MID_WINDOW).max()), 2),
        "high20": round(float(highs.tail(LONG_WINDOW).max()), 2),
        "sma20": round(float(closes.tail(20).mean()), 2),
        "sma50": round(float(closes.tail(50).mean()), 2),
        "vol": int(volumes.iloc[-1]),
        "volavg20": int(volumes.tail(20).mean()),
        "bars": [
            [
                str(frame.index[i].date()),
                round(float(frame["Open"].iloc[i]), 2),
                round(float(highs.iloc[i]), 2),
                round(float(lows.iloc[i]), 2),
                round(float(closes.iloc[i]), 2),
                int(volumes.iloc[i]),
            ]
            for i in range(len(frame) - 4, len(frame))
        ],
    }


def main():
    snapshot = {}
    for ticker in TICKERS:
        frame = yf.Ticker(ticker).history(period="6mo", interval="1d", auto_adjust=False).dropna()
        if len(frame) < MIN_BARS:
            snapshot[ticker] = {"error": "insufficient_bars", "bars": len(frame)}
            continue
        snapshot[ticker] = describe(ticker, frame)
    print(json.dumps(snapshot, indent=1))


if __name__ == "__main__":
    main()
