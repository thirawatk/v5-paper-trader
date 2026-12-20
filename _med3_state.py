#!/usr/bin/env python3
"""Print today's state for VOO/SPY/VXUS alongside the setup flags."""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
from medallion_pullback_study import build_features, fetch_daily_bars  # noqa: E402


def main() -> int:
    for ticker, start in (("SPY", "1993-01-01"), ("VOO", "2010-01-01"), ("VXUS", "2011-01-01")):
        bars = fetch_daily_bars(ticker, start)
        if bars is None:
            print(ticker, "download failed")
            continue
        frame = build_features(bars)
        frame["dd"] = frame["close"] / frame["high252"] - 1.0
        last = frame.iloc[-1]
        print(f"{ticker} {frame.index[-1].date()} close={last.close:.2f} dd={last.dd*100:.2f}% "
              f"rsi={last.rsi:.1f} sma100={last.sma100:.2f} ema200={last.ema200:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
