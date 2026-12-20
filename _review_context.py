"""Print the daily bars and indicators the 3-expert review needs.

Reads TradingView daily data through the shared logged-in client and
prints, per ticker, the last few OHLCV bars plus ATR/RSI/MACD/Stoch.
"""
from __future__ import annotations

import sys

from tvDatafeed import Interval

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
from tv_feed import get_client  # noqa: E402

EXCHANGES = {
    "SPY": ["AMEX", "NYSE"],
    "ZS": ["NYSE", "NASDAQ"],
    "AMZN": ["NASDAQ"],
    "MKSI": ["NASDAQ"],
}
BAR_COUNT = 260
SHOWN_BARS = 8


def fetch(symbol: str):
    client = get_client()
    for exchange in EXCHANGES[symbol]:
        frame = client.get_hist(
            symbol=symbol, exchange=exchange, interval=Interval.in_daily, n_bars=BAR_COUNT
        )
        if frame is not None and not frame.empty:
            return frame
    raise RuntimeError(f"no data for {symbol}")


def ema(values: list[float], span: int) -> list[float]:
    alpha = 2.0 / (span + 1.0)
    out = [values[0]]
    for value in values[1:]:
        out.append(alpha * value + (1.0 - alpha) * out[-1])
    return out


def rsi(closes: list[float], length: int = 14) -> float:
    gains, losses = [], []
    for prev, cur in zip(closes[:-1], closes[1:]):
        change = cur - prev
        gains.append(max(change, 0.0))
        losses.append(max(-change, 0.0))
    avg_gain = sum(gains[-length:]) / length
    avg_loss = sum(losses[-length:]) / length
    if avg_loss == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + avg_gain / avg_loss)


def atr(highs: list[float], lows: list[float], closes: list[float], length: int = 14) -> float:
    ranges = [
        max(high - low, abs(high - prev_close), abs(low - prev_close))
        for high, low, prev_close in zip(highs[1:], lows[1:], closes[:-1])
    ]
    return sum(ranges[-length:]) / length


def stoch_k(highs: list[float], lows: list[float], closes: list[float], length: int = 14) -> float:
    window_high = max(highs[-length:])
    window_low = min(lows[-length:])
    if window_high == window_low:
        return 50.0
    return 100.0 * (closes[-1] - window_low) / (window_high - window_low)


def macd_hist(closes: list[float]) -> float:
    fast = ema(closes, 12)
    slow = ema(closes, 26)
    macd = [f - s for f, s in zip(fast, slow)]
    signal = ema(macd, 9)
    return macd[-1] - signal[-1]


def describe(symbol: str) -> None:
    frame = fetch(symbol)
    closes = [float(v) for v in frame["close"]]
    highs = [float(v) for v in frame["high"]]
    lows = [float(v) for v in frame["low"]]
    volumes = [float(v) for v in frame["volume"]]
    avg_volume = sum(volumes[-20:]) / 20
    print(f"\n=== {symbol} ===")
    print(
        f"close={closes[-1]:.2f} rsi={rsi(closes):.1f} atr={atr(highs, lows, closes):.2f} "
        f"stoch={stoch_k(highs, lows, closes):.1f} macd_hist={macd_hist(closes):.2f} "
        f"vol_ratio={volumes[-1] / avg_volume:.2f}x sma20={sum(closes[-20:]) / 20:.2f} "
        f"sma50={sum(closes[-50:]) / 50:.2f} sma100={sum(closes[-100:]) / 100:.2f} "
        f"high20={max(highs[-20:]):.2f} low20={min(lows[-20:]):.2f}"
    )
    print("date        open    high    low     close    volume")
    for ts, o, h, l, c, v in list(
        zip(frame.index, frame["open"], highs, lows, closes, volumes)
    )[-SHOWN_BARS:]:
        print(f"{ts.date()} {o:7.2f} {h:7.2f} {l:7.2f} {c:7.2f} {v:10.0f}")


for ticker in ("SPY", "ZS", "AMZN", "MKSI"):
    try:
        describe(ticker)
    except Exception as exc:  # data is best-effort; report and continue
        print(f"\n=== {ticker} ===\nDATA UNAVAILABLE: {exc}")
