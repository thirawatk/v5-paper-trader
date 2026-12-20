"""Fresh post-close readings for the three names the 04:30 monitor fired on.

Every level is recomputed from Yahoo daily bars so the panel review can be
checked against one source of truth rather than a hand-built table.
"""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")

from scratch_bars import close_location, fetch_daily_bars, simple_moving_average

SETUPS = {
    "AMZN": {"stop": 236.95, "tp": 275.34, "entry_low": 252.35, "entry_high": 257.78},
    "GEV": {"stop": None, "tp": None, "fib_786": 753.32, "prior_low": None},
    "ACMR": {"stop": None, "tp": None, "fib_786": 46.52, "prior_low": 38.40},
    "CRWV": {"stop": None, "tp": None, "fib_786": 49.34, "prior_low": None},
}


def average_true_range(bars, period=14):
    true_ranges = []
    for previous, current in zip(bars[:-1], bars[1:]):
        true_ranges.append(
            max(
                current["high"] - current["low"],
                abs(current["high"] - previous["close"]),
                abs(current["low"] - previous["close"]),
            )
        )
    window = true_ranges[-period:]
    return sum(window) / len(window)


def describe(symbol, setup):
    bars = fetch_daily_bars(symbol)
    closes = [bar["close"] for bar in bars]
    prior_volumes = [bar["volume"] for bar in bars[:-1]]
    average_volume_20 = sum(prior_volumes[-20:]) / 20
    last_bar = bars[-1]
    atr = average_true_range(bars)

    print(f"== {symbol} == C {last_bar['close']:.2f} loc{close_location(last_bar):.0f}% "
          f"vol{last_bar['volume'] / average_volume_20:.2f}x")
    print(f"   SMA20 {simple_moving_average(closes, 20):.2f} | SMA50 "
          f"{simple_moving_average(closes, 50) or float('nan'):.2f} | ATR14 {atr:.2f} "
          f"({atr / last_bar['close'] * 100:.2f}%)")
    for bar in bars[-5:]:
        print(f"   {bar['date']} H{bar['high']:.2f} L{bar['low']:.2f} C{bar['close']:.2f} "
              f"loc{close_location(bar):.0f}% vol{bar['volume'] / average_volume_20:.2f}x")

    stop = setup.get("stop")
    if stop and setup.get("tp"):
        entry = last_bar["close"]
        risk = entry - stop
        reward = setup["tp"] - entry
        print(f"   R:R at close entry {entry:.2f} -> risk {risk:.2f}, reward {reward:.2f}, "
              f"R1 {reward / risk:.2f}, p_be {1 / (1 + reward / risk) * 100:.1f}%")
        print(f"   stop distance = {risk / atr:.2f} ATR")


if __name__ == "__main__":
    for symbol, setup in SETUPS.items():
        try:
            describe(symbol, setup)
        except Exception as exc:
            print(f"== {symbol} == FAILED: {exc}")
