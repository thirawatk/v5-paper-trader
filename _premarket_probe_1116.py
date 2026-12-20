"""Read-only pre-market probe: latest intraday bar per symbol."""

import warnings

warnings.filterwarnings("ignore")

SYMBOLS = (("ZS", "NYSE"), ("AMZN", "NASDAQ"), ("SPY", "AMEX"))
BAR_COUNT = 6


def fetch_last_bar(tv, interval, symbol: str, exchange: str):
    """Return the latest bar as a dict, or None when the feed has no bars."""
    frame = tv.get_hist(symbol, exchange, interval=interval, n_bars=BAR_COUNT)
    if frame is None or frame.empty:
        return None
    last = frame.iloc[-1]
    return {"close": float(last["close"]), "volume": float(last["volume"]), "time": frame.index[-1]}


def report_bar(symbol: str, bar) -> None:
    if bar is None:
        print(f"{symbol}: no intraday bars (market closed)")
        return
    print(f"{symbol}: close {bar['close']:.2f} vol {bar['volume']:.0f} @ {bar['time']}")


def main() -> None:
    from tvDatafeed import Interval, TvDatafeed

    tv = TvDatafeed()
    for symbol, exchange in SYMBOLS:
        try:
            bar = fetch_last_bar(tv, Interval.in_5_minute, symbol, exchange)
        except Exception as exc:  # noqa: BLE001 - a probe reports, never crashes
            print(f"{symbol}: ERROR {type(exc).__name__}: {str(exc)[:120]}")
            continue
        report_bar(symbol, bar)


if __name__ == "__main__":
    main()
