"""Regime read: distance to the SPY trend gate, volume contraction, MA stack."""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")

from scratch_bars import close_location, fetch_daily_bars, simple_moving_average

GATE = 732.71


def fmt(value):
    return "n/a" if value is None else f"{value:.2f}"


def report_symbol(symbol):
    bars = fetch_daily_bars(symbol, bar_range="1y")
    closes = [bar["close"] for bar in bars]
    prior_volumes = [bar["volume"] for bar in bars[:-1]]
    average_volume_20 = sum(prior_volumes[-20:]) / 20
    last_bar = bars[-1]
    prior_close = bars[-2]["close"]

    print(f"== {symbol} == C {last_bar['close']:.2f} "
          f"({(last_bar['close'] / prior_close - 1) * 100:+.2f}%) "
          f"loc{close_location(last_bar):.0f}% vol{last_bar['volume'] / average_volume_20:.2f}x "
          f"bars={len(bars)}")
    print(f"   SMA20 {fmt(simple_moving_average(closes, 20))} | "
          f"SMA50 {fmt(simple_moving_average(closes, 50))} | "
          f"SMA200 {fmt(simple_moving_average(closes, 200))}")
    print(f"   gate {GATE} -> {last_bar['close'] / GATE * 100 - 100:+.2f}%")
    recent = bars[-5:]
    print("   last5 " + " ".join(
        f"{bar['date'][5:]}:{bar['close']:.2f}/{bar['volume'] / average_volume_20:.2f}x"
        for bar in recent
    ))


if __name__ == "__main__":
    for symbol in ["SPY", "QQQ", "SVXY"]:
        try:
            report_symbol(symbol)
        except Exception as exc:
            print(f"== {symbol} == FAILED: {exc}")
