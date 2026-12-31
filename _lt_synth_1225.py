#!/usr/bin/env python3
"""Verify R multiples and the 85/15 dollar split for the LT DCA review.

Entry sizes are given as a share of one normal monthly DCA tranche, so the
output is in dollars per $1,000 of tranche.
"""
TRANCHE = 1000.0
VOO_WEIGHT = 0.85
VXUS_WEIGHT = 0.15

LEVELS = {
    "VOO": {
        "price": 680.68,
        "stops": {"VAL 670.49": 670.49, "EMA200 672.15": 672.15, "2ATR 659.02": 659.02},
        "targets": {"52w high 718.47": 718.47, "VPOC 707.57": 707.57, "VAH 714.11": 714.11},
    },
    "VXUS": {
        "price": 78.50,
        "stops": {"52w low 74.30": 74.30, "2ATR 76.32": 76.32},
        "targets": {"EMA200 81.62": 81.62, "SMA50 80.62": 80.62, "SMA100 83.55": 83.55},
    },
}


def r_multiple(entry, stop, target):
    risk = entry - stop
    if risk <= 0:
        return None
    reward = target - entry
    return reward / risk


def report():
    for ticker, data in LEVELS.items():
        print(f"== {ticker} entry {data['price']}")
        for stop_label, stop in data["stops"].items():
            distance = data["price"] - stop
            for target_label, target in data["targets"].items():
                r = r_multiple(data["price"], stop, target)
                if r is None:
                    continue
                breakeven = 1 / (1 + r) * 100
                print(f"  stop {stop_label:16s} dist {distance:6.2f} | target {target_label:16s} R={r:5.2f} breakeven={breakeven:5.1f}%")
    print()
    print(f"Tranche ${TRANCHE:,.0f} -> VOO ${TRANCHE * VOO_WEIGHT:,.0f} / VXUS ${TRANCHE * VXUS_WEIGHT:,.0f}")
    for share in (25, 33, 50, 60, 100):
        total = TRANCHE * share / 100
        print(f"{share:3d}% pulled forward: total ${total:,.0f} -> VOO ${total * VOO_WEIGHT:,.0f} / VXUS ${total * VXUS_WEIGHT:,.0f}")


if __name__ == "__main__":
    report()
