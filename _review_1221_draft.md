# 📡 Entry Monitor 3-Expert Review — 21 Dec 2026

| Ticker | Verdict | Action | Entry | Stop | TP1 | TP2 | Size |
|---|---|---|---|---|---|---|---|
| **FBK** | **AGREE — gate not met** (3/3) | Closed 44.19 with closeLoc **12.5%** on 3.18x — volume landed on a *down* close. Gate needs close >44.55 **AND** closeLoc ≥66.7% | gate close > $44.55 | $42.54 | $46.30 | $48.20 | **0** |
| **AMZN** | **MODIFIED — wait for retest** (2 of 3) | Monitor's UPTREND entry sits 2.50% below close, R1 **0.96** at that level. 18 Dec was a 2.06x SOS bar; the trade is the BUEC retest, not this bar | $254–256 retest | $253.87 | $275.34 | $290.00 | **0** |
| **MRVL** | **AGREE — gate not met** (3/3) | 2nd touch of 176.92 on *shrinking* range (0.98 → 0.59 ATR) with rising volume — shortening of thrust at the ceiling. Gate 179.65 is +2.54% away | gate close > $179.65 | $158.77 | $207.03 | $225.00 | **0** |
| **GEV** | **AGREE — no trade** (3/3) | «UPTREND» label is wrong: the dip band 862.28–907.24 is **overhead**, not below. Vol 1.08x. 1 sh = $817 vs $293 cap | — | $776.63 | $1052.78 | — | **0** |
| **MKSI** | **AGREE — plan retired** (3/3) | TP1 216.40 is 0.25 ATR above spot; 18 Dec closeLoc 34.8% on 1.03x. «STOP ZONE» string is a stale mislabel on a flat book | — | $191.56 | $216.40 | $229.76 | **0** |
| **ACMR** | **AGREE — no trade** (3/3) | 18 Dec was an inside day on 1.02x. Price 6.93% ABOVE the re-arm gate; stop 0.81 ATR. Four stop revisions = curve-fit | — | $36.06 | $41.58 | $43.36 | **0** |
| **AMKR** | **AGREE — watch only** (3/3) | 16 Dec spring at 28.94 held; 3 bars of shrinking range on falling volume. No SOS (0.47 ATR bar) | — | $28.94 | $36.85 | $40.00 | **0** |
| **GOOG** | **MODIFIED — label error** (3/3) | «testing support at 280» is backwards: 280 is **overhead** supply; high 279.26 closed 0.65 below. 2.05x + 91.5% closeLoc is a real bar but unconfirmed | close > $279.26 on ≥1.5x | $271.60 | $295.77 | $319.35 | **0** |

**Session:** 04:30 ICT Mon 21 Dec 2026 · last completed US session = **Fri 18 Dec 2026** · **Book: FLAT, 0 positions**, cash **$7,326.71** · 1% risk unit **$73.27** · 4% single-name cap **$293.07**.
**Sleeve (job 6282d2f46c82 owns it):** capital $1,014.39, peak $1,025.87 — **2 open** — ON 1.1137 sh @ $71.05 **+$0.84**, DXPE 0.4554 sh @ $163.59 **+$0.40** (total open P&L **+$1.24**). AVGO exited 18 Dec at TP1 $381.91.

**Regime gate: OPEN — 2nd consecutive close above SMA20, and first real volume print of the bounce.**
SPY $727.39 (+1.15%), SMA20 $718.09 (**+1.30%**), SMA50 $742.00 (−1.97%), SMA100 $754.42 (−3.58%), EMA200 −2.70% (proxy), RSI(W) 51.5, ATR $13.66 (1.88%), closeLoc **92.3%**, vol **1.64x**, 18 Dec range $13.76 = **1.01 ATR**.
Sequence: 14 Dec closeLoc 0.7% → 16 Dec +1.10% / 77.3% → 17 Dec +3.30% / 99.3% @**1.15x** → 18 Dec +1.15% / 92.3% @**1.64x**. This is the first time volume has confirmed the reclaim; 17 Dec's was a price move without a liquidity event.

> **Position authority:** `POSITIONS = {}` — this desk holds nothing. ON and DXPE are the **sleeve's** positions; they are analysed here for information only and owned by job 6282d2f46c82.

---

## 🔢 Arithmetic verified before the panel

Wilder-seeded RSI14/ATR14 on 6 months of daily bars. The monitor's RSI is a simple average and is discarded.

| Ticker | Monitor RSI | Verified RSI(W) | ATR14 | ATR% | closeLoc | vol |
|---|---|---|---|---|---|---|
| FBK | 14.5 | **25.7** | $1.37 | 3.09% | **12.5%** | 3.18x |
| AMZN | 56.0 | **57.1** | $8.41 | 3.18% | 70.2% | 2.06x |
| MRVL | 68.3 | **57.8** | $12.52 | 7.15% | 77.0% | 1.22x |
| GEV | 55.5 | **56.2** | $44.40 | 5.43% | 77.8% | 1.08x |
| MKSI | 56.9 | **53.5** | $12.67 | 5.94% | **34.8%** | 1.03x |
| ACMR | 40.8 | **47.2** | $3.19 | 7.68% | 95.0% | 1.02x |
| AMKR | 43.7 | **48.7** | $2.26 | 6.82% | 78.3% | 1.54x |
| GOOG | 40.1 | **49.1** | $9.73 | 3.49% | 91.5% | 2.05x |
| SPY | — | **51.5** | $13.66 | 1.88% | 92.3% | 1.64x |

| Plan | Recompute (approved levels) | Verdict |
|---|---|---|
| FBK gate 44.55 / stop 42.54 / TP1 46.30 | R1 **0.87** (p_be 53.5%), stop **1.47 ATR** | R1 < 1.0 — **structurally unprofitable at the gate** |
| AMZN 257.78 / 239.56 / 275.34 | R1 **0.96** (p_be 50.9%), stop 2.17 ATR | R1 < 1.0. At market 264.38: R1 **0.44** (69.4%) |
| MRVL 179.65 / 158.77 / 207.03 | R1 **1.31** (p_be 43.3%), stop 1.67 ATR | Geometry ok — price +2.54% away |
| GEV 862.28 / 776.63 / 1052.78 | R1 **2.22** (p_be 31.0%), stop 1.93 ATR | Best R on the board, **0 shares allowed** |
| MKSI 208.58 / 191.56 / 216.40 | R1 **0.46** (p_be 68.5%) | Retired; TP1 only 0.25 ATR above spot |
| ACMR 38.65 / 36.06 / 41.58 | R1 **1.13** (p_be 46.9%), stop **0.81 ATR** | Gate passes geometry, FAILS on volume; stop sub-1-ATR |
| AMKR 32.65 / 28.94 / 36.85 | R1 **1.13** (p_be 46.9%), stop 1.64 ATR | No live trigger |
| GOOG 275.79 / 255.82 / 295.77 | R1 **1.00** (p_be 50.0%), stop 2.05 ATR | Reclaim level is behind us; at market R1 **0.75** |

**Whole-share sizing under the 4% cap ($293.07):** FBK 6 sh ($267 / risk $12.06), AMZN 1 sh ($258 / $18.22), MRVL 1 sh ($180 / $20.88), GEV **0 sh**, MKSI 1 sh, ACMR 7 sh ($271 / $18.13), AMKR 8 sh ($261 / $29.68), GOOG 1 sh ($276 / $19.97). The 1% unit is never reachable — the cap binds on every name, so every trade is a **16–29% token** of the stated 1% risk.

---

## 🟡 FBK — C $44.19 (−0.47%) — AGREE: gate not met, and the volume was a seller

O $44.28 / H $44.89 / L $44.09, closeLoc **12.5%**, vol **3.18x** (1.24M vs ~547k), RSI(W) **25.7**, ATR $1.37.
15 Dec −3.45% @1.76x → 16 Dec spring low $42.54 on 2.00x (closeLoc 79.5%) → 17 Dec +2.05% @1.40x / 83.6% → **18 Dec −0.47% on 3.18x closing at 12.5% of range**.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 0.87 (p_be 53.5%) fails even at the gate. 6 sh = $267, risk $12.06 = 16.5% of the unit. No edge — a 3.18x flush into the close is forced selling whose price is already cleared |
| Wyckoff | **NO TRADE — effort on the wrong side** | 18 Dec is wide-ish range, close bottom fifth, volume 2.3x prior = textbook *weak* close on high volume. That is supply absorbing the 44.55–44.89 reclaim, not SOS. First ceiling 44.89 → 46.30 |
| Medallion | **NO TRADE — false-signal 9/10** | Volume is direction-blind: 3.18x ∧ closeLoc 12.5% = **seller**. This is the rubric's own worked example, occurring live |

**FINAL — FBK: not armed. 3/3. The 3.18x print is a distribution bar, not a spring confirmation.**

- Three of four legs fail or neutralise: RSI(W) 25.7 passes (>25), but **closeLoc 12.5% fails** (needs ≥66.7%) and close 44.19 is below the gate.
- The gate is **+0.81% (+0.26 ATR) away** — but a gate that fires on a closeLoc-12% bar does not arm. Re-arm needs close **> $44.55 on ≥1.2x AND closeLoc ≥66.7%**.
- Kill: close **< $42.54** (16 Dec low) voids the spring.
- Wyckoff's flip condition: a two-bar close back **> $44.89** on ≥1.5x would convert the 16 Dec low from failed spring to LPS.

---

## 🟢 AMZN — C $264.38 (+1.91%) — MODIFIED: wait for the retest, stop off 253.87

O $260.90 / H $266.71 / L $258.89, closeLoc 70.2%, vol **2.06x** (89.6M vs ~47M), RSI(W) 57.1, ATR $8.41, SMA20 $255.14, SMA50 $256.59, 20d high **$267.00**.
16 Dec SC $245.56 (closeLoc 76%, 0.74x) → 17 Dec wide reclaim 74% closeLoc → 18 Dec +1.91% @2.06x.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE at monitor levels** | The approved plan (257.78 / 239.56) gives R1 **0.96** — below 1.0 — and that entry is 2.50% *below* spot. At market: R1 0.44 |
| Wyckoff | **MODIFIED — arm the BUEC retest** | 18 Dec qualifies as SOS (upper third, 2.06x, 0.93 ATR) but it is the *third* bar of the leg and closed 2.33 off the high. The monitor's 239.56 stop is **2.95 ATR** — pays for the whole structure. Structural stop is 253.87 (17 Dec LPS, 1.25 ATR) |
| Medallion | **WATCH ONLY — 5/10** | 2.06x ∧ 70.2% is one of only two genuinely direction-confirmed prints in the batch. But n_eff = 1, and 267.00 is 0.99% overhead |

**FINAL — AMZN: no trade. 2 of 3 would arm a retest menu; the desk takes nothing at 264.38.**

- The monitor's numbers are internally inconsistent: entry 257.78 with stop 239.56 only pays **R1 0.96** (p_be 50.9%) at the entry, and **0.44** at market. Both are coin-flips or worse after costs.
- If price returns to **$254–256** (SMA50 256.59 / SMA20 255.14), a **stop at 253.87 (17 Dec LPS, 1.25 ATR)** gives R1 ≈ **1.59** and R2 ≈ **2.50** to $275.34 — the only version of this trade with an edge.
- 1 sh = $257.78 = 24.9% of the risk unit; the 4% cap allows exactly one share.
- Kill: close **< $253.87** on ≥1.2x voids the 18 Dec SOS; **< $245.56** confirms the bounce was an upthrust.
- Do not chase above $266.71 — that is the 20d high and the top of the 18 Dec bar.

---

## 🔴 MRVL — C $175.20 (−0.84%) — AGREE: gate not met, and the thrust is shortening

O $172.31 / H $176.91 / L $169.47, closeLoc 77.0%, vol 1.22x, RSI(W) 57.8, ATR $12.52, SMA50 $179.65, 20d high **$176.92**, 6m low $117.80.
17 Dec +11.02% @2.9x (0.98 ATR, closeLoc 98.2%) → 18 Dec **lower high 176.91 vs 176.92** on a shrinking range (0.98 → **0.59 ATR**) with **higher** volume (32.9M → 35.7M).

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **ARMED on the gate only** | At 179.65: R1 **1.31** (p_be 43.3%), stop 1.67 ATR — the only name clearing both gates. Do **not** take the market version (R1 0.44) |
| Wyckoff | **WATCH ONLY** | 17 Dec was the best single bar on the board, but 18 Dec is a lower high on shrinking range with rising volume = **shortening of thrust + high-volume stall at the same ceiling**. Distribution risk, not confirmation |
| Medallion | **NO TRADE — 7/10** | -0.84% close with rising volume is exhaustion, not continuation. ρ_SPY 0.836; 176.92 gate calibrated to an earlier impulse |

**FINAL — MRVL: not armed. 3/3. The gate is right, the price is not there.**

- Gate: close **> $179.65 on ≥1.2x** → entry 179.65, stop 158.77 (1.67 ATR), TP1 207.03, TP2 225.00, R1 1.31. **+2.54% (+0.36 ATR) away**.
- Two consecutive bars failed to clear 176.92 — the level is now supply until proven otherwise.
- Tighter structural stop if it does clear: 164.62 (17 Dec LPS, 0.85 ATR) — but that is sub-1-ATR and would need its own gap adjustment.
- Kill: close **< $164.62** after a breakout means the +11% bar was an upthrust.

---

## 🔴 GEV — C $817.66 (+1.55%) — AGREE: no trade, and the monitor label is inverted

O $801.25 / H $822.65 / L $800.20, closeLoc 77.8%, vol **1.08x**, RSI(W) 56.2, ATR $44.40, SMA50 $817.26 (**price sits exactly on it**), SMA100 $892.76, 20d high $869.93.
Three-bar markup 706.16 → 817.66 (+15.8%) with volume 1.08x — **no expansion anywhere in the leg**; range shrinking 32.63 → 26.00 → **22.45 ATR-cents**.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE — unsizable** | R1 2.22 at the dip band is the best arithmetic on the board, but 1 sh = $817 vs a $293 cap → **0 shares**. At market the stop is 0.92 ATR |
| Wyckoff | **NO TRADE — no SOS** | Close in upper third but range 0.51 ATR (narrowest of the leg) and vol 1.08x: a *tag* of the broken SMA50, not a thrust through it. SOT into the wall |
| Medallion | **NO TRADE — 8/10** | Vol gate fails outright at 1.08x. The «dip entry 907.24–862.28» describes a level 5.46% **above** spot — a chase of a move that has not happened |

**FINAL — GEV: no trade. 3/3. Structurally unsizable at $293 cap; the dip band is overhead, not a dip.**

- The monitor says «UPTREND — entry on dip 907.24–862.28 — Stop 776.63 — TP 1052.78». Every level is written for a price 8% higher than spot. At 817.66 those levels are not a plan.
- The only structural reference here is 869.93 (20d high) — and 3 Dec's 869.93 high is the *source* of the entire six-session decline to 671.79, so it is supply confluence, not a target.
- Kill: rejection plus a close **< $790.00** (17 Dec low) turns 800–822 into an upthrust and reopens 731.42.

---

## 🔴 MKSI — C $213.27 (−2.00%) — AGREE: plan retired, «STOP ZONE» is a stale mislabel

O $213.70 / H $217.49 / L $211.02, closeLoc **34.8%**, vol 1.03x, RSI(W) 53.5, ATR $12.67, SMA50 $208.58, SMA20 $201.13, SMA100 $241.32.
17 Dec 217.62 (0.47 ATR, the weakest up-bar of the bounce) → 18 Dec −2.00% on 1.03x. Two narrow bars under 219.60 on flat volume = SOT, no initiative.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 0.46 (p_be 68.5%) at the retired 208.58 entry; at market 213.27 the R1 is 0.14 (87.4%). Plan dead |
| Wyckoff | **NO TRADE — range, Phase B** | Price inside 191.12–227.00, both bars under 219.60 on flat volume. TP1 216.40 is only **0.25 ATR** above spot — void on R:R, not on opinion |
| Medallion | **NO TRADE — 9/10** | vol 1.03x fails; re-opening a retired plan is itself a multiple-testing artifact (retired, then re-triaged) |

**FINAL — MKSI: no trade. 3/3. The monitor's «MKSI STOP ZONE $213.27 — swing SL ≈ $245» line is a stale mislabel from the retired plan — there is no position, and the book is flat.**

- 208.58 remains the downside magnet (SMA50); 219.60 is the ceiling. Nothing between is tradeable.
- Re-arm only on a close **> $219.60 on ≥1.5x** with a fresh plan ID. Do not revive the retired numbers.

---

## 🔴 ACMR — C $41.53 (+0.34%) — AGREE: no trade, inside day, gate is behind us

O $40.52 / H $41.62 / L $39.83, closeLoc 95.0%, vol **1.02x**, RSI(W) 47.2, ATR $3.19, SMA20 $41.19, SMA50 $47.21, SMA100 $61.81.
17 Dec +7.59% (1.16M) → **18 Dec inside day** (H 41.62 < 41.53, L 39.83) on 1.02x. Price is **6.93% above** the 38.65 re-arm gate.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | At market R1 **0.01** (p_be 99.1%). Gate stop 36.06 = **0.81 ATR** — sub-1-ATR: one normal ATR of overshoot turns −1R into −2.2R |
| Wyckoff | **NO TRADE — reject the plan** | Four stop revisions (38.55 → 37.60 → 36.95 → 36.06) retro-fit to post-hoc swing lows; the real structural stop is the 6m low 35.72 (1.82 ATR). Inside day = exhaustion |
| Medallion | **NO TRADE — 8/10** | 6 panels / 4 stop revisions over 6 closes = parameter tuning. Vol 1.02x does not confirm the 13% two-bar rip |

**FINAL — ACMR: no trade. 3/3. The re-arm gate sits 6.93% BELOW price — the level has been run through on price twice, twice without volume.**

- Stop $35.72 (6m low, 1.82 ATR) is the only honest invalidation. Everything between 36.06 and 37.60 is a fitted parameter.
- No re-arm until a *fresh* close >38.65 on ≥1.2x after a pullback — and only after the stop is restated at ≥1.0 ATR.

---

## 🟡 AMKR — C $33.15 (−1.22%) — AGREE: watch only, spring held but no initiative

O $32.90 / H $33.38 / L $32.32, closeLoc 78.3%, vol 1.54x, RSI(W) 48.7, ATR $2.26, SMA20 $32.60, SMA50 $36.50, SMA100 $44.08, 6m low $28.94.
16 Dec spring $28.94 (closeLoc 1%, 0.69 ATR — *low-volume* shakeout) → 17 Dec 33.56 → 18 Dec narrow 0.47 ATR bar, 78% closeLoc, on falling volume.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **WATCH ONLY** | Hypothetical 32.65 / 28.94 / 36.85 gives R1 1.13 and stop 1.64 ATR — both pass — but **no live trigger exists**. A paper exercise |
| Wyckoff | **WATCH ONLY — Phase A→B** | 16 Dec spring at 28.94 held and the range shrank 1.56 → 1.27 → 1.21 → 1.06 (SOT) on falling volume = "no supply, no demand". 18 Dec 0.47 ATR bar is not an SOS |
| Medallion | **WATCH ONLY — 6/10** | 1.54x on a −1.22% close with upper-third close is a base print, not a direction confirmation. Nothing to act on |

**FINAL — AMKR: watch only. 3/3. The spring is intact, the demand is absent.**

- Needs a wide-range close **> $33.64 on ≥1.5x** to arm; the first real acceptance zone is **SMA50 $36.50** (1.48 ATR up).
- Kill: close **< $32.32** voids the 18 Dec test; **< $29.95** the spring failed.

---

## 🟡 GOOG — C $278.61 (+1.21%) — MODIFIED: «support at 280» is inverted, it is overhead

O $274.76 / H $279.26 / L $271.60, closeLoc **91.5%**, vol **2.05x** (50.8M vs ~20M), RSI(W) 49.1, ATR $9.73, SMA20 $276.17, SMA50 $294.44, SMA100 $318.77, 20d high $298.15.
16 Dec low $255.82 is the low of the whole decline — a **BC, not a spring** (no prior AR to shake out).

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **WATCH ONLY — no chase** | R1 exactly 1.00 (p_be 50.0%) at the 275.79 reclaim — which is now 0.88% *behind* us. At market: R1 0.75 (57.0%). A coin flip minus spread |
| Wyckoff | **MODIFIED — SOS in progress, not confirmed** | Wide range + upper-third close + 2.05x all meet, but the bar failed to clear the 280 shelf (closed 0.65 below its high) and the range shrank vs 17 Dec. **280 is resistance, not support** |
| Medallion | **WATCH ONLY — 5/10** | 2.05x ∧ 91.5% is the second genuinely direction-confirmed print in the batch, but n_eff = 1 and it is the *second* up day, +6.17% above the 15 Dec base |

**FINAL — GOOG: watch only. 3/3. The bar is real; the level is not yet taken.**

- Confirmation: close **> $279.26 on ≥1.5x** would confirm the SOT-resolved breakout toward SMA50 $294.44 (1.63 ATR).
- Kill: close **< $271.60** (18 Dec low) stalls the SOS; **< $266.91** on ≥1.2x breaks the 16 Dec BC with no structure below.
- The monitor's 280 "support" line inverts the level — 280 is the 9 Dec close (278.59) / 4 Dec close (281.75) supply shelf.

---

## ⚖️ Effective bets — measured, not asserted

| Pair | ρ (10d) | Reading |
|---|---|---|
| SPY ~ NVDA | **+0.933** | index beta |
| SPY ~ NVDU | +0.930 | index beta (2x NVDA — one bet with NVDA) |
| SPY ~ ADI | +0.904 | index beta |
| SPY ~ DXPE | +0.901 | index beta (sleeve) |
| SPY ~ TXN | +0.900 | index beta |
| SPY ~ AMKR | +0.876 | index beta |
| SPY ~ ACMR | +0.875 | index beta |
| SPY ~ AMZN | +0.870 | index beta |
| SPY ~ GOOG | +0.869 | index beta |
| SPY ~ MRVL | +0.836 | index beta |
| SPY ~ ON | +0.834 | index beta (sleeve) |
| SPY ~ FBK | +0.794 | **no longer a decoupler (was 0.53 on 16 Dec)** |
| SPY ~ MKSI | +0.767 | index beta |
| SPY ~ GEV | +0.700 | mid-beta |
| SPY ~ CRWV | +0.665 | mid-beta |
| SPY ~ AVGO | +0.533 | most decoupled of the traded names |
| SPY ~ GDDY | **+0.223** | **the only real decoupler on the board** |

**Effective N = 2.27 for the 27-name board** (λ₁ 17.5 = **64.8%** of variance; next eigenvalue 2.32).
Same-complex pairs: ACMR~ADI 0.976, ON~ADI 0.973, ON~MCHP 0.971, ACMR~AMKR 0.970, ADI~TXN 0.969, MKSI~AMKR 0.966, ACMR~ON 0.965, AMKR~ADI 0.963, MRVL~MTZ 0.963, MRVL~AMKR 0.961, MCHP~ADI 0.959, DXPE~MTZ 0.956, MRVL~ACMR 0.948, MRVL~MKSI 0.930, NVDU~NVDA 1.000.

**The semis cohort (ACMR, AMKR, MKSI, MRVL, ON, MCHP, ADI, TXN, GFS, MTZ, DXPE, AVGO) is ONE bet.** The 18 Dec move was that single factor. Sizing two of them is one position at double size against a $293 cap.

---

## ⚠️ Data caveats

- **Monitor RSI is a simple average** — FBK 14.5 vs **25.7** Wilder, MRVL 68.3 vs 57.8, ACMR 40.8 vs 47.2, AMKR 43.7 vs 48.7, GOOG 40.1 vs 49.1. Discarded for all decisions. FBK's 14.5 would read as capitulation; Wilder says 25.7 — the floor has been crossed.
- **The monitor's «MKSI STOP ZONE $213.27» block is a stale mislabel** from the retired plan — no position exists.
- **GEV «UPTREND — entry on dip 907.24–862.28» is written for a price 8% higher than spot.** The band is overhead. Every level in that section is stale.
- **GOOG «testing psychological support at $280» is inverted** — 280 is overhead supply (9 Dec close 278.59, 4 Dec close 281.75). Close 278.61 sits 0.65 below the 279.26 high.
- **The 4% cap binds on every name.** At 1% risk ($73.27) the cap allows 1 share for AMZN/MRVL/GOOG, 0 for GEV. Realised risk per trade is 16–29% of the stated unit, not 100%.
- **AMZN's approved plan (257.78 / 239.56) computes R1 0.96** — below 1.0. The monitor still fires «UPTREND» on it.

---

## Desk conclusion

**Zero entries, zero new arms. Book stays flat at $7,326.71.**

What changed since the 18 Dec panel:

1. **SPY's reclaim got its volume** — 18 Dec +1.15% on **1.64x**, closeLoc 92.3%, closing above SMA20 (+1.30%) for the second session. First genuine volume expansion of the bounce (17 Dec was 1.15x).
2. **FBK's 3.18x print was a distribution bar** — closeLoc **12.5%** on the highest volume in months means supply absorbed the 44.55–44.89 reclaim. The gate is +0.81% away but a closeLoc-12% bar cannot arm it.
3. **AMZN printed the board's cleanest SOS** (2.06x, closeLoc 70.2%, 0.93 ATR) — but its approved entry sits 2.50% below spot giving R1 0.96, and its stop is 2.95 ATR. The trade is a $254–256 retest with a 253.87 stop.
4. **MRVL stalled at 176.92 on shrinking range with rising volume** — shortening of thrust at the ceiling; the +2.54% SMA50 gate is still the only live trigger.
5. **Sleeve opened two new positions on 19 Dec** — ON 1.1137 sh @ 71.05 and DXPE 0.4554 sh @ 163.59, both R1 1.20, both +1.32 / +1.69 ATR from their stops, total open P&L +$1.24.
6. **Effective N = 2.27, λ₁ = 64.8%** — the entire semis cohort is one bet; GDDY (ρ 0.223) is the only decoupler on the board.

**Nearest live conditions, in order:**

1. **FBK gate** — close **> $44.55 on ≥1.2x AND closeLoc ≥66.7%**. **+0.81% (+0.26 ATR) away.** R1 0.87 at that level remains below 1.0.
2. **TXN** — 20d high **$300.34**, **+0.15% (+0.03 ATR) away**, vol 3.55x, closeLoc 97.3%.
3. **GDDY** — SMA20 **$101.44**, **−0.50% away**; only 0.223-SPY-beta decoupler left.
4. **VLO** — 20d high **$361.61**, **+1.19% away**, vol 2.35x.
5. **GOOG** — close **> $279.26 on ≥1.5x** to confirm; **+0.23% away**.
6. **NVDA** — close **> $139.39** (SMA20 reclaim); already **+1.30% above** it, needs a close.
7. **AMZN** — retest **$254–256** with stop $253.87; 2.50% below spot.
8. **MRVL** — close **> $179.65 on ≥1.2x**; **+2.54% away**.

*Paper/planning levels only — no live orders placed by this agent.*
