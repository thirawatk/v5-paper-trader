import yfinance as yf
import pandas as pd

TICKERS = ["VOO", "VXUS", "SPY", "^VIX", "^GSPC"]


def load_closes(ticker: str) -> pd.DataFrame:
    frame = yf.download(ticker, period="3mo", interval="1d", progress=False, auto_adjust=False)
    if frame is None or frame.empty:
        raise ValueError(f"no data returned for {ticker}")
    if isinstance(frame.columns, pd.MultiIndex):
        frame.columns = frame.columns.get_level_values(0)
    return frame.dropna()


def describe_ticker(ticker: str) -> None:
    try:
        frame = load_closes(ticker)
    except Exception as exc:
        print(f"{ticker}: ERR {exc}")
        return

    close = frame["Close"]
    last = float(close.iloc[-1])
    ret5 = (last / float(close.iloc[-6]) - 1) * 100 if len(close) > 6 else float("nan")
    ret20 = (last / float(close.iloc[-21]) - 1) * 100 if len(close) > 21 else float("nan")
    high_3m = float(frame["High"].max())
    low_3m = float(frame["Low"].min())
    volume_20d = float(frame["Volume"].tail(20).mean())
    volume_3d = float(frame["Volume"].tail(3).mean())

    print(
        f"{ticker}: last={last:.2f} 5d={ret5:+.2f}% 20d={ret20:+.2f}% "
        f"3mHigh={high_3m:.2f} 3mLow={low_3m:.2f} bars={len(frame)}"
    )
    print("   last8:", " ".join(f"{x:.2f}" for x in close.tail(8).tolist()))
    if volume_20d:
        print(f"   vol3/vol20={volume_3d / volume_20d:.2f}")


for symbol in TICKERS:
    describe_ticker(symbol)
