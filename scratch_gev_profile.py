"""Compare the GEV answer-print set for the Sep-Nov decline as a market profile.

Price bins are $10 wide; count sessions that closed in each bin.
The point of control (POC) is the bin with the most closes.
"""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")

from scratch_bars import fetch_daily_bars

BIN_WIDTH = 10.0
LOOKBACK_DAYS = 60


def bin_label(price):
    lower = int(price // BIN_WIDTH) * BIN_WIDTH
    return lower


def build_profile(bars):
    counts = {}
    for bar in bars:
        key = bin_label(bar["close"])
        counts[key] = counts.get(key, 0) + 1
    return counts


def point_of_control(counts):
    """Bin with the most closes; ties break toward the higher price."""
    return max(sorted(counts), key=lambda level: counts[level])


if __name__ == "__main__":
    bars = fetch_daily_bars("GEV", bar_range="6mo")[-LOOKBACK_DAYS:]
    counts = build_profile(bars)
    print(f"GEV closes over last {LOOKBACK_DAYS} sessions, $10 bins "
          f"({bars[0]['date']} -> {bars[-1]['date']})")
    for level in sorted(counts, reverse=True):
        bar = "#" * counts[level]
        print(f"  ${level:>7.0f}-{level + BIN_WIDTH:<7.0f} {counts[level]:>3} {bar}")
    poc = point_of_control(counts)
    print(f"  POC bin = ${poc:.0f}-{poc + BIN_WIDTH:.0f} ({counts[poc]} closes)")
    highest = max(counts.values())
    total = sum(counts.values())
    print(f"  sessions binned: {total}, max bin {highest}")
