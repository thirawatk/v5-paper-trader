"""Phase A/B structure test: did the 08 Dec bar close above the prior 5-bar high?

A breakout confirmation needs a higher high AND a close above the recent shelf.
Also reports what the monitor's own trigger rule would have required.
"""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")

from scratch_bars import close_location, fetch_daily_bars

SHELF_LOOKBACK = 3


def shelf_check(symbol, prior_gate_price, gate_level):
    bars = fetch_daily_bars(symbol)[-8:]
    last_bar = bars[-1]
    shelf = bars[-(SHELF_LOOKBACK + 1):-1]
    shelf_high = max(bar["high"] for bar in shelf)
    shelf_low = min(bar["low"] for bar in shelf)

    print(f"== {symbol} ==")
    for bar in shelf:
        print(f"   shelf {bar['date']} H{bar['high']:.2f} L{bar['low']:.2f} "
              f"C{bar['close']:.2f} loc{close_location(bar):.0f}%")
    print(f'   last {last_bar["date"]} H{last_bar["high"]:.2f} L{last_bar["low"]:.2f} '
          f'C{last_bar["close"]:.2f} loc{close_location(last_bar):.0f}%')
    print(f"   shelf high {shelf_high:.2f} | shelf low {shelf_low:.2f}")
    print(f"   broke shelf high? {'YES' if last_bar['high'] > shelf_high else 'NO'} "
          f"| closed above shelf high? "
          f"{'YES' if last_bar['close'] > shelf_high else 'NO'}")
    print(f"   closed above {gate_level} ({prior_gate_price})? "
          f"{'YES' if last_bar['close'] > prior_gate_price else 'NO'}")
    below_gate = (last_bar["close"] / prior_gate_price - 1) * 100
    print(f"   distance to gate: {below_gate:+.2f}%")


if __name__ == "__main__":
    shelf_check("AMZN", prior_gate_price=258.81, gate_level="monitor SMA20")
    print()
    shelf_check("GEV", prior_gate_price=753.32, gate_level="fib 78.6%")
