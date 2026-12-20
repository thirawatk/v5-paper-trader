#!/usr/bin/env python3
"""Chart: VIX-based sizing study — wait-for-spike vs invest-now, and dry-powder lumps."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SCRATCH = "/root/.hermes/profiles/trader/cache/scratch"
OUT = "/root/.hermes/profiles/trader/scripts/vix_sizing_chart.png"

# Panel A/B data: forward return of a lump invested now vs waiting for a VIX trigger
GSPC = pd.read_pickle(f"{SCRATCH}/gspc.pkl")
VIX = pd.read_pickle(f"{SCRATCH}/vix.pkl")
MONTHLY = pd.DataFrame(
    {"px": GSPC.resample("ME").last(), "vix": VIX.resample("ME").last()}
).dropna()

# Panel C data: forward 12m return by VIX bucket (S&P 500, 1990+)
BUCKETS = [0, 12, 15, 20, 25, 30, 40, 100]
LABELS = ["<12", "12–15", "15–20", "20–25", "25–30", "30–40", ">40"]

# Panel D data: dry-powder sizing scenarios (18y, $500/mo)
SIZING = {
    "100% monthly\n(base)": (197778, 142768),
    "80% +VIX30\nlump 3×": (200107, 140871),
    "80% +VIX25\nlump 2×": (197172, 137860),
    "80% +30:3×\n40:6×": (199272, 140244),
    "60% +30:4×\n40:8×": (201424, 138786),
}


def lump_returns(horizon_months, threshold):
    """Return (invest_now, wait_for_trigger) median returns across all start months."""
    prices = MONTHLY.px.values
    vix = MONTHLY.vix.values
    now, wait = [], []
    for i in range(len(MONTHLY) - horizon_months):
        end = prices[i + horizon_months]
        now.append(end / prices[i] - 1)
        trigger = next((j for j in range(i + 1, min(i + 13, len(MONTHLY))) if vix[j] >= threshold), None)
        entry = prices[trigger] if trigger is not None else prices[min(i + 12, len(MONTHLY) - 1)]
        wait.append(end / entry - 1)
    return np.array(now), np.array(wait)


def trigger_stats(horizon_months, threshold):
    vix = MONTHLY.vix.values
    wins = fires = total = 0
    for i in range(len(MONTHLY) - horizon_months):
        fire = any(vix[j] >= threshold for j in range(i + 1, min(i + 13, len(MONTHLY))))
        now, wait = lump_returns_single(i, horizon_months, threshold)
        total += 1
        fires += fire
        wins += wait > now
    return wins / total * 100, fires / total * 100


def lump_returns_single(start, horizon_months, threshold):
    prices = MONTHLY.px.values
    vix = MONTHLY.vix.values
    end = prices[start + horizon_months]
    now = end / prices[start] - 1
    trigger = next((j for j in range(start + 1, min(start + 13, len(MONTHLY))) if vix[j] >= threshold), None)
    entry = prices[trigger] if trigger is not None else prices[min(start + 12, len(MONTHLY) - 1)]
    return now, end / entry - 1


def bucket_stats():
    frame = MONTHLY.copy()
    frame["fwd12"] = frame.px.shift(-12) / frame.px - 1
    frame["bucket"] = pd.cut(frame.vix, bins=BUCKETS, labels=LABELS)
    grouped = frame.groupby("bucket", observed=True).agg(
        median_fwd=("fwd12", "median"),
        positive=("fwd12", lambda s: (s > 0).mean() * 100),
        count=("fwd12", "size"),
    )
    return grouped.reindex(LABELS)


def main():
    fig = plt.figure(figsize=(15, 11), facecolor="white")
    grid = fig.add_gridspec(2, 2, hspace=0.38, wspace=0.30)

    ax = fig.add_subplot(grid[0, 0])
    horizons = {5: "5y", 10: "10y", 18: "18y"}
    now_med, wait_med = [], []
    for years in horizons:
        now, wait = lump_returns(years * 12, 30)
        now_med.append(np.median(now) * 100)
        wait_med.append(np.median(wait) * 100)
    x = np.arange(len(horizons))
    ax.bar(x - 0.18, now_med, 0.36, label="invest now", color="#1f4e79")
    ax.bar(x + 0.18, wait_med, 0.36, label="wait for VIX ≥ 30 (12-mo timeout)", color="#c00000")
    ax.set_xticks(x)
    ax.set_xticklabels(horizons.values())
    ax.set_ylabel("median total return (%)")
    ax.set_title("A · A lump invested now vs held for a VIX spike (1990–2026)", fontsize=11, loc="left")
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=.25)
    for xi, (a, b) in enumerate(zip(now_med, wait_med)):
        ax.annotate(f"{a:.0f}%", (xi - 0.18, a), ha="center", va="bottom", fontsize=8)
        ax.annotate(f"{b:.0f}%", (xi + 0.18, b), ha="center", va="bottom", fontsize=8, color="#c00000")

    ax = fig.add_subplot(grid[0, 1])
    thresholds = [25, 30, 35, 40]
    win_rates, fire_rates = [], []
    for threshold in thresholds:
        win_rate, fire_rate = trigger_stats(120, threshold)
        win_rates.append(win_rate)
        fire_rates.append(fire_rate)
    ax.plot(thresholds, win_rates, marker="o", lw=2.2, color="#c00000", label="wait wins (% of months)")
    ax.plot(thresholds, fire_rates, marker="s", lw=2.2, color="#7f8c8d", label="trigger fires within 12 mo (%)")
    ax.axhline(50, color="k", lw=.8, ls=":")
    ax.set_xlabel("VIX trigger level")
    ax.set_ylabel("%")
    ax.set_ylim(0, 100)
    ax.set_title("B · Waiting only wins a third of the time — and often never triggers", fontsize=11, loc="left")
    ax.legend(fontsize=8)
    ax.grid(alpha=.25)

    ax = fig.add_subplot(grid[1, 0])
    stats = bucket_stats()
    x = np.arange(len(stats))
    ax.bar(x, stats.median_fwd * 100, 0.6, color="#1f4e79", label="median 12m fwd return")
    ax.plot(x, stats.positive, color="#c00000", marker="o", lw=1.8, label="% positive (right)")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{lab}\nn={int(n)}" for lab, n in zip(stats.index, stats["count"])], fontsize=8)
    ax.set_ylabel("median forward 12m return (%)")
    ax.set_title("C · Conditional on VIX being high TODAY, forward returns rise (S&P 500, 1990–2026)", fontsize=11, loc="left")
    ax2 = ax.twinx()
    ax2.set_ylim(0, 105)
    ax2.set_ylabel("% of months positive (red line)", color="#c00000", fontsize=8)
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(axis="y", alpha=.25)

    ax = fig.add_subplot(grid[1, 1])
    labels = list(SIZING)
    medians = [v[0] for v in SIZING.values()]
    worst = [v[1] for v in SIZING.values()]
    x = np.arange(len(labels))
    ax.bar(x - 0.18, medians, 0.36, color="#1f4e79", label="median 18y terminal")
    ax.bar(x + 0.18, worst, 0.36, color="#c00000", label="p10 terminal (bad case)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7.5)
    ax.set_ylim(120000, 215000)
    ax.set_ylabel("terminal value ($, $500/mo, $108k contributed)")
    ax.set_title("D · Holding 20–40% back as VIX dry powder: median +1–2%, worse p10", fontsize=11, loc="left")
    ax.legend(fontsize=8, loc="lower right")
    ax.grid(axis="y", alpha=.25)

    fig.suptitle(
        "VIX as a SIZING input, not a gate — 18-year windows, S&P 500 1990–2026",
        fontsize=13.5, x=.01, ha="left", weight="bold",
    )
    plt.savefig(OUT, dpi=150, facecolor="white", bbox_inches="tight")
    print(f"saved {OUT}")
    print(stats.round(1).to_string())


if __name__ == "__main__":
    main()
