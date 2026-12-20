# 🎚️ VIX as a Sizing Input — Does Lumping on VIX Spikes Beat Steady Buying?

**Tested:** 23 Nov 2026 · S&P 500 daily 1990–2026 (VIX era) · 18-year accumulation windows, sampled every 3 months (76 windows)
**Contributions:** $500/mo (or $108,000 total per window) · cash credited 0%/yr unless stated

---

## 1. Answer in one line

**Sizing up when VIX is already extreme works. Holding cash back waiting for a spike does not.** The two halves of "lump when VIX is significant" are not equally good — the *conditional* half has evidence, the *waiting* half has costs.

---

## 2. The waiting half fails

A lump invested immediately vs the same lump held until VIX ≥ 30 (12-month timeout, then invest anyway):

| Horizon | Invest now | Wait for VIX ≥ 30 | Wait wins | 50/50 staged |
|---|---|---|---|---|
| 5y | **+61.1%** | +51.4% | **32%** | +58.4% |
| 10y | **+114.0%** | +96.0% | **33%** | +109.2% |
| 18y | **+193.1%** | +171.6% | **36%** | +177.0% |

Threshold sensitivity (10-year horizon):

| Trigger | Wait wins | Trigger fires within 12 months |
|---|---|---|
| VIX ≥ 25 | 35% | 49% |
| VIX ≥ 30 | 33% | 33% |
| VIX ≥ 35 | 29% | 20% |
| VIX ≥ 40 | 28% | **13%** |

The 12-month timeout is the killer: at VIX ≥ 40 the signal fires only 13% of the time, so 87% of the time you sat in cash for a year and then bought **higher**. Waiting won a third of the time and lost two-thirds — and the losses were bigger than the wins.

---

## 3. The sizing half works — but only above VIX 30

Conditional on VIX **today**, S&P 500 forward 12-month returns (monthly, 1990–2026):

| VIX bucket | n | Median 12m fwd | 25th pct | % positive |
|---|---|---|---|---|
| < 12 | 36 | +11.6% | +3.5% | 86.1% |
| 12–15 | 101 | +11.4% | +4.9% | 86.1% |
| 15–20 | 142 | +11.2% | +4.6% | 78.9% |
| **20–25** | 83 | +11.1% | **−12.9%** | **62.7%** |
| **25–30 ← today** | 47 | **+11.8%** | +1.6% | 74.5% |
| 30–40 | 24 | **+20.1%** | +9.3% | 79.2% |
| > 40 | 10 | **+29.5%** | **+26.4%** | **100%** |

Two things jump out:

1. **VIX 12–30 is a flat plateau at ~11%** — the median forward return does not improve at all through the "elevated" zone. VIX 28 (today, 93rd percentile) is **not** a step-up zone by this measure.
2. **The step-up is real only at VIX ≥ 30** (+20.1%, and the 25th percentile is still +9.3%) and at VIX > 40 (+29.5% median, 25th percentile +26.4%, 10 of 10 positive). That is where size belongs.
3. **VIX 20–25 is the trap** — 62.7% positive and a −12.9% 25th-percentile outcome. Moderate fear is where lump-summing hurts most.

---

## 4. Holding "dry powder" for the spikes: a wash, not an edge

Fraction of each month's contribution held back, then deployed in lumps when VIX crosses a level (18-year windows; this run includes a rolling 3-year VIX-percentile sweep, so the window set is 64 rather than 76 and the base is higher):

| Scenario | Median terminal | p10 (bad case) | Beat 100% monthly | Avg lumped |
|---|---|---|---|---|
| 100% monthly (base) | $218,104 | $153,816 | — | $0 |
| 80% + VIX ≥ 30, 3× | $220,167 | $153,484 | **48%** | $17,752 |
| 80% + VIX ≥ 25, 2× | $217,129 | $150,744 | 19% | $18,628 |
| 80% + VIX 30:3× / 40:6× | $219,243 | $153,084 | 42% | $18,219 |
| 60% + VIX 30:4× / 40:8× | $221,924 | $153,458 | **52%** | $35,803 |
| **80% + VIX 3-yr percentile ≥ 90, 3×** | **$201,702** | **$144,889** | **0%** | $9,328 |
| 100% monthly + extra cash on VIX ≥ 30 | $218,104 | $153,816 | null test¹ | $0 |

¹ The last row is a **null test, not evidence**: with every contribution already invested there is no reserve for the trigger to deploy, so it reproduces the base exactly. It only becomes a real strategy if you commit *external* cash to it.

**Two findings:**

1. **Best case is a coin flip.** Holding 20–40% back and lumping at VIX 30/40 gains a median of +$1k to +$3.8k (+0.5–1.7% on $108k contributed) and wins 42–52% of windows. That is noise, not edge — and the p10 is flat-to-worse in every variant.
2. **Defining "significant" as a percentile of VIX's own history is the worst variant tested** — median −$16.4k (−7.5%), 0 of 64 windows won. In calm regimes the 90th percentile is a mild absolute level (15–17), so the reserve gets spent on shallow dips and then has nothing left for the real one. Regime-relative thresholds look smarter and perform worse.

---

## 5. Why the waiting half loses

- **Time-in-market dominates.** Contributions that arrive early compound through every subsequent rise; cash parked waiting for fear earns nothing and buys at whatever price the timeout delivers.
- **Your trigger buys the first dip, not the bottom.** The first VIX ≥ 30 print is usually early in a decline, so a lump lands above the average of the months that follow.
- **The trigger is rare exactly when you want it.** VIX ≥ 40 fires within a year 13% of the time — so most of the "waiting" is spent at higher prices than the day you decided to wait.
- **The one reliable edge is conditional, not predictive.** Bucket returns rise with VIX *at the moment of purchase*; they say nothing about whether to defer a purchase.

---

## 6. The rule that survives

Keep it as a **sizing ladder applied to cash you already hold** — never as a reason to pause contributions:

| VIX state | Size of the deployment (× the normal tranche) | Evidence |
|---|---|---|
| < 20 | 1.0× | baseline, ~11% median |
| 20–25 | **1.0× or less** | worst bucket: 62.7% positive, p25 −12.9% |
| 25–30 (today) | 1.0–1.5× | ~11.8% median — no step-up |
| **30–40** | **2×** | +20.1% median, p25 +9.3% |
| **> 40** | **3–4×** | +29.5% median, p25 +26.4%, 10/10 positive |

Applied to today: **VIX 28.4** (93rd percentile, 25–30 bucket) → *normal tranche, not a jumbo*. Keep the ladder armed for 30 and 40; that is where the statistics actually change. The 40+ trigger has fired only 10 times since 1990 — when it does, it deserves the largest cheque you're willing to write.

---

## 7. Caveats

- VIX > 40 has **n = 10** monthly observations; treat 100% positive as suggestive, not proven.
- 18-year windows overlap heavily across the 1990–2026 sample (~2–4 independent windows).
- S&P 500 **price** index (no dividends) — dividends would favour investing sooner, strengthening the conclusion.
- One regime: the modern VIX (1990→) is not the 1928–1990 market. The DD-only test on 1928–2026 gives the same answer (steady beats timing in all 38 windows).
- Nothing here is a forecast; it is a distribution of historical outcomes conditional on a state variable.

*Generated 23 Nov 2026 · analysis only, no orders placed.*
