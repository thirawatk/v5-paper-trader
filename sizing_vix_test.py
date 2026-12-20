#!/usr/bin/env python3
"""Sizing study: does holding cash back to lump-sum on VIX spikes beat steady investing?

Compares 18-year accumulation windows (monthly $500) where a fraction of each
contribution is held as dry powder and deployed in lumps when VIX crosses a level.
"""
import numpy as np
import pandas as pd

SCRATCH = "/root/.hermes/profiles/trader/cache/scratch"
MONTHS = 216
MONTHLY = 500.0
WINDOW_STEP = 3


def load_monthly():
    gspc = pd.read_pickle(f"{SCRATCH}/gspc.pkl")
    vix = pd.read_pickle(f"{SCRATCH}/vix.pkl")
    frame = pd.DataFrame(
        {"px": gspc.resample("ME").last(), "vix": vix.resample("ME").last()}
    ).dropna()
    return frame


def simulate(prices, vix, start, invest_fraction, triggers):
    """Run one accumulation window. triggers = [(vix_level, multiple_of_monthly), ...]."""
    cash = units = lumped = 0.0
    for offset in range(MONTHS):
        i = start + offset
        price = prices[i]
        cash += MONTHLY
        base = MONTHLY * invest_fraction
        if base > 0:
            units += base / price
            cash -= base
        remaining = cash
        for level, multiple in triggers:
            if vix[i] >= level and remaining > 1:
                amount = min(remaining, multiple * MONTHLY)
                units += amount / price
                remaining -= amount
                lumped += amount
        cash = remaining
    return units * prices[start + MONTHS - 1] + cash, lumped


SCENARIOS = {
    "A 100% monthly (base)": (1.0, []),
    "B 80% + VIX>=30 lump 3x": (0.8, [(30, 3)]),
    "C 80% + VIX>=25 lump 2x": (0.8, [(25, 2)]),
    "D 80% + VIX 30:3x / 40:6x": (0.8, [(30, 3), (40, 6)]),
    "E 60% + VIX 30:4x / 40:8x": (0.6, [(30, 4), (40, 8)]),
}


def main():
    frame = load_monthly()
    prices = frame.px.values
    vix = frame.vix.values
    starts = [i for i in range(len(frame) - MONTHS) if i % WINDOW_STEP == 0]

    results = {name: [] for name in SCENARIOS}
    lumped = {name: [] for name in SCENARIOS}
    for start in starts:
        for name, (fraction, triggers) in SCENARIOS.items():
            terminal, lump_total = simulate(prices, vix, start, fraction, triggers)
            results[name].append(terminal)
            lumped[name].append(lump_total)

    baseline = np.array(results["A 100% monthly (base)"])
    print(f"windows: {len(starts)} | {frame.index.min().date()} -> {frame.index.max().date()}")
    print(f"{'scenario':30}{'median$':>10}{'p10$':>9}{'beat base':>11}{'lumped$':>10}")
    for name in SCENARIOS:
        values = np.array(results[name])
        print(
            f"{name:30}{np.median(values):10,.0f}{np.percentile(values, 10):9,.0f}"
            f"{(values >= baseline).mean() * 100:10.0f}%{np.mean(lumped[name]):10,.0f}"
        )


if __name__ == "__main__":
    main()
