# 📡 Entry Monitor 3-Expert Review — 17 Dec 2026

| Ticker | Verdict | Action | Entry | Stop | TP1 | TP2 | Size |
|---|---|---|---|---|---|---|---|
| **CRWV** | **AGREE — no trade** (3/3) | +14.35% on 1.18x, closeLoc 93.1% — buyer but no volume event. R1 0.84 at the 16 Dec low stop | $47.16 (not now) | $42.96 | $50.67 | $56.93 | **0** |
| **FBK** | **MODIFIED — SPRING WATCH, not arm** | RSI(W) 19.5, 2.00x, closeLoc 79.5% — gate fired on a *buyer*, but RSI < 25 and stop 0.68 ATR | gate > $44.55 | $42.54 | $44.55 | $46.30 | **0** |
| **ACMR** | **AGREE — arm stays dead** (3/3) | 0.50x volume, close $38.47 < re-arm gate $38.65. 5th panel unchanged | gate > $38.65 | $36.06 | $41.58 | $43.36 | **0** |
| **GEV** | **AGREE — no trade** (3/3) | 8.63% on 1.03x — short-covering, not a liquidity event. R1 0.77, unsizable | — | $706.16 | $814.00 | $869.93 | **0** |
| **MKSI** | **AGREE — plan retired** (3/3) | +6.82% on 1.04x into SMA50 $210.64. Numbers look good, structure does not | — | $191.80 | $227.00 | $242.44 | **0** |
| **AVGO** (sleeve) | **HOLD — stop $329.40 intact** (3/3) | Reclaimed $360.68 (+2.10% vs fill), cushion 1.68 ATR. Cut early < $345 | $353.27 (done) | **$329.40** | $381.91 | $412.94 | 0.2144 sh · risk $5.12 |
| **UAL** (sleeve) | **CLOSED — stop hit** | Exited 17 Dec @ $106.87, −$5.12 (−1.0R). Prior panel's $106.87 stop worked | — | — | — | — | **flat** |

**Session:** 04:30 ICT Thu 17 Dec 2026 · last completed US session = **Wed 16 Dec 2026** (broad +1.1% to +14% risk-on bounce).
**Book (this job):** **FLAT, 0 positions**, cash **$7,326.71** · 1% risk unit **$73.27** · 4% single-name cap **$293.07**.
**Sleeve (job 6282d2f46c82 owns it):** capital $1,013.38 (peak $1,023.62) — **1 open** — AVGO 0.2144 sh @ $353.27 (+$1.59, +2.10%). UAL closed at stop.
**Regime gate:** SPY **$696.15 (+1.10%)** — RSI(W) 36.1, ATR $12.92, vol 0.98x, closeLoc 77.2%, 6m low $686.75, below SMA20 $718.06 / SMA50 $744.09 / EMA200 $747.07. Gate **CLOSED — 8th consecutive session**. Needs **+3.15%** to SMA20.

> **Position authority:** `POSITIONS = {}` — this desk holds nothing. AVGO is the **sleeve's** position, analysed here, exited by job 6282d2f46c82. **UAL is closed** (17 Dec, stop, −$5.12) — no stop trail exists for a position that is gone.

---

## 🔢 Arithmetic verified before the panel

All figures from 127 daily bars, **Wilder-seeded RSI14/ATR14**. Monitor RSI is a simple average and disagrees — BCC 17.4 monitor vs **26.4** verified, WTM 14.5 vs **24.5**, FBK 9.2 vs **19.5**.

| Ticker | Monitor RSI | Verified RSI(W) | ATR14 | ATR% | closeLoc | vol |
|---|---|---|---|---|---|---|
| CRWV | 55.9 | **48.6** | $5.21 | 11.04% | 93.1% | 1.18x |
| FBK | 9.2 | **19.5** | $1.44 | 3.30% | 79.5% | 2.00x |
| ACMR | 46.3 | **41.1** | $3.32 | 8.62% | 82.9% | 0.50x |
| GEV | 56.8 | **50.0** | $45.87 | 5.98% | 92.2% | 1.03x |
| MKSI | 60.2 | **50.6** | $13.05 | 6.35% | 78.1% | 1.04x |
| AVGO | 72.0 | **60.1** | $18.62 | 5.16% | 52.4% | 1.09x |
| BCC | 17.4 | **26.4** | $2.50 | 4.51% | 11.5% | 1.63x |
| WTM | 14.5 | **24.5** | $56.58 | 2.88% | 66.0% | 1.12x |

| Plan | Recompute | Verdict |
|---|---|---|
| CRWV $47.16 / stop $42.96 (16 Dec low) / TP1 $50.67 | R1 **0.84** (p_be 54.5%), stop **0.81 ATR** | **R1 < 1.0 = structurally unprofitable** |
| CRWV $47.16 / stop $39.55 (14 Dec close) | R1 **0.46** (p_be 68.4%), stop 1.46 ATR | Wider stop kills the payoff |
| FBK $43.51 / stop $42.54 / TP1 $44.55 | R1 **1.07** (p_be 48.3%), stop **0.68 ATR** | Sub-1-ATR stop — noise clips it |
| ACMR $38.47 / stop $36.06 / TP1 $41.58 | R1 **1.29** (p_be 43.7%), stop **0.73 ATR** | Gate FAILED (vol 0.50x, price < $38.65) |
| GEV $767.07 / stop $706.16 / TP1 $814.00 | R1 **0.77** (p_be 56.5%), stop 1.33 ATR | R1 < 1.0; 0.38 sh at cap = $293 |
| MKSI $205.33 / stop $191.80 / TP1 $227.00 | R1 **1.60** (p_be 38.4%), stop 1.04 ATR | Numbers fine — retired plan, no volume |
| AVGO fill $353.27 / stop $329.40 / TP1 $381.91 | R1 **1.20** (p_be 45.5%), stop **1.28 ATR** from fill | Valid at fill; from close R1 0.68 |

**Rule applied:** R1 ≥ 1.0 is necessary, not sufficient. A stop inside one ATR is not a stop.

---

## 🟢 CRWV — C $47.16 (+14.35%) — AGREE, no trade, 3/3

Open $43.69, high $47.47, low $42.96, **closeLoc 93.1%**, vol **1.18x**, RSI(W) 48.6, ATR $5.21.
Sequence: 14 Dec low $39.52 (closeLoc 1%) → 15 Dec $41.24 → 16 Dec **+14.35%** to $47.16, reclaiming SMA20 $45.66 (still 13% below SMA50 $54.40).

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 0.84 at the 16 Dec low stop (p_be 54.5%); at the 14 Dec close stop 1.46 ATR but R1 0.46. Buying the top tick of a 1.30-ATR bar is chasing, not edge |
| Wyckoff | **NO TRADE** | Wide-range up bar, closeLoc 93%, but vol **1.18x is not an SOS** (needs >1.5x). Phase A/B, selling-climax candidate at $39.52 |
| Medallion | **NO TRADE — 8/10** | One-bar +2.7 ATR bounce; gate fails on volume. ρ_SPY 0.60 — one of the less correlated names, but a single-bar event has no statistical support |

**FINAL — CRWV: no trade. 3/3. The biggest single-day move on the board does not qualify.**

- Stop 16 Dec low $42.96 is only **0.81 ATR** away — an average session removes it.
- Revisit on: close **> $47.47** (16 Dec high) on ≥1.5x **and** a higher low above $44.71. None met.
- Size if it ever re-arms: 6.21 sh = $293 (cap binds). Not a decision for today.

---

## 🟡 FBK — C $43.51 (+1.66%) — MODIFIED: SPRING WATCH, not arm

Open $43.10, high $43.76, low **$42.54 (fresh 6m low)**, closeLoc **79.5%**, vol **2.00x**, RSI(W) **19.5**, ATR $1.44.
16 Dec was the **first up-close in 8 sessions** — and the volume gate fired on a **buyer** (2.00x, upper-range close), not a seller.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | Gate requires RSI(W) > 25 — at 19.5 it fails. Stop $42.54 = **0.68 ATR**; R1 1.07 at p_be 48.3% is a phantom payoff built on a noise stop |
| Wyckoff | **SPRING WATCH** | New 6m low $42.54 tagged on 2.00x, closeLoc 79.5% = selling-climax/spring signature. Phase A/B. Target HVN $49.4 (SMA20). Needs a higher low + SOS bar |
| Medallion | **WATCH** | Only name in the batch where the **volume gate AND close-location test both pass** — and they point the same way (buyer). But it is one bar in a closed regime. False-signal 6/10 |

**FINAL — FBK: SPRING WATCH. Not armed. 3/3 agree the tape improved, 2/3 say wait.**

- This is the **first genuine buyer print** on FBK in 8 sessions — that is a real change from the 15 Dec panel (1.76x on a −3.45% bar closing at the low).
- But: RSI(W) 19.5 is below the 25 floor, and a 0.68-ATR stop cannot be risked at this size.
- **Arm condition:** close **> $44.55** on ≥1.2x **and** closeLoc ≥ 66.7% **and** RSI(W) > 25 → stop $42.54, TP1 $44.55, TP2 $46.30. Needs +2.4% to the gate.
- Effective size at the gate: 6.74 sh = $293 (cap binds) — risk $6.53.

---

## 🔴 ACMR — C $38.47 (+6.57%) — AGREE, arm stays dead, 3/3

High $38.83, low $36.72, closeLoc 82.9%, vol **0.50x**, RSI(W) 41.1, ATR $3.32. 6m low $35.72 unbroken.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | Re-arm gate requires close > $38.65 on ≥1.2x. Close $38.47 **fails on price**, vol **0.50x fails on volume**. Stop 0.73 ATR |
| Wyckoff | **NO TRADE** | 0.50x volume through the $41.52 ceiling = **shortening of thrust**, not demand. Phase B, supply overhead |
| Medallion | **NO TRADE — 9/10** | Prior signed t ≈ +0.6 — indistinguishable from zero. 5th panel unchanged; churn is institutionalised overfitting |

**FINAL — ACMR: arm stays dead. 3/3. Re-arm only when all three conditions hold.**

- Re-arm: close **> $38.65** on ≥1.2x **and** closeLoc ≥ 66.7% → stop $36.06, TP1 $41.58, TP2 $43.36.
- **Closest name on the board: $38.47 is +0.47% from the $38.65 re-arm close.** The volume leg is the wall — 0.50x on a +6.57% bar, so a close above $38.65 on 1.2x+ volume tomorrow is the first genuine re-arm in 5 panels.
- 5 panels, 4 stop revisions — the desk's clearest curve-fit signal stays on the record.

---

## 🔴 GEV — C $767.07 (+8.63%) — AGREE, no trade, 3/3

Open $737.00, high $769.62, low $737.00, closeLoc 92.2%, vol 1.03x, RSI(W) 50.0, ATR $45.87.
15 Dec closed at the exact low $706.16 → 16 Dec gapped up and held the range.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 **0.77** to $814 — breakeven needs 56.5%. 0.38 sh at the cap = $293 notional; one 1-ATR slip = −$45.87 > the whole cap |
| Wyckoff | **SPRING WATCH** | 15 Dec closeLoc 0% SOW at $706, 16 Dec reclaim of SMA20 $747.31 on **1.03x = average, not a liquidity event**. Phase B |
| Medallion | **NO TRADE — 7/10** | One-bar bounce; gate did not fire on volume (1.03x). Below SMA50 $824.73, RSI 50.0 neutral |

**FINAL — GEV: no trade. 3/3. Structurally unsizable on this desk.**

- Trigger (unchanged): green close **> $730.62** on ≥1.5x, **or** capitulation < $684.66 on >1.5x. Neither met — 1.03x.
- The binding constraint remains $767/share vs the $293 cap.

---

## 🔴 MKSI — C $205.33 (+6.82%) — AGREE, plan retired, 3/3

High $207.15, low $198.85, closeLoc 78.1%, vol 1.04x, RSI(W) 50.6, ATR $13.05.
Bounce back to SMA20 $200.37 — still below SMA50 $210.64.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 1.60 (p_be 38.4%) looks great — but the plan is retired, vol 1.04x is no confirmation, and the 20d high $227 is the exact ceiling |
| Wyckoff | **NO TRADE** | Ordinary phase-B bounce, 1.04x, closeLoc 78%. 15 Dec low $191.80 is the only structural stop (1.04 ATR) |
| Medallion | **NO TRADE — 8/10** | Volume gate did not fire (1.04x). One-bar bounce above SMA20; no statistical support |

**FINAL — MKSI: no trade. 3/3. Do not un-retire a plan on a single +6.8% bar.**

- The monitor's "MKSI STOP ZONE $205.33" block is a **stale mislabel** from the retired plan — no position exists, ignore it.

---

## 🟡 AVGO (sleeve) — C $360.68 (+3.07%) — HOLD, stop $329.40 intact, 3/3

Open $362.94, high $368.52, low $352.06, closeLoc 52.4%, vol 1.09x, RSI(W) 60.1, ATR $18.62.
Sleeve: 0.2144 sh @ $353.27 · stop $329.40 · TP1 $381.91 · TP2 $412.94 · capital_risked $5.12 · **+$1.59 (+2.10%)**.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **HOLD** | Stop 1.68 ATR from close — cushion survives a normal session. From fill R1 1.20 (p_be 45.5%); from close only 0.68R of runway left to TP1 |
| Wyckoff | **HOLD — tighten watch** | Reclaimed $360.68 after the $359.22 lower high; 11 Dec SOS low $329.50 − 0.10 = stop is structural. 16 Dec was **not** an SOS (vol <1.2x, closeLoc mid-range) |
| Medallion | **HOLD, no add** | closeLoc 52.4% = directionless bar, neither buyer nor seller. No stop breach, no exhaustion print. ρ_SPY 0.41 — genuinely partly decoupled |

**FINAL — AVGO: HOLD at $329.40. 3/3. No add.** *(Sleeve job 6282d2f46c82 executes.)*

- Stop **1.68 ATR** below the close (8.7%) — leave it. 16 Dec closeLoc mid-range means no new conviction either way.
- **Cut early on close < $345** (the structure breaks before the stop does). Stop itself stays $329.40.
- No add: gate closed, and 16 Dec was not an SOS bar.

---

## ⚫ UAL (sleeve) — CLOSED 17 Dec @ $106.87, −$5.12 (−1.0R)

The prior panel's structural stop held: 16 Dec closed $104.75 (−3.04%), the $106.87 level broke, the sleeve exited at $106.87 for **−$5.12** on 0.7354 sh.

- The 16 Dec panel was **HOLD at $106.87** (Wyckoff: stop is structural at the 11 Dec SOS low $106.97 − 0.10; Thorp and Medallion both read 0.23 ATR as "not risk control"). **Thorp's read was the correct one** — the stop was one average session away and it got taken.
- Lesson for the record: a stop inside 1 ATR is a noise exit — the level was structural, but the *width* was mispriced. No stop trail exists now; UAL is flat in the sleeve book.

---

## ⚖️ Effective bets — measured, not asserted

| Pair | ρ (10d) | Reading |
|---|---|---|
| SPY ~ FBK | **0.53** | partial decoupler — the only gate that fired on a buyer |
| SPY ~ GEV | 0.74 | index beta |
| SPY ~ MKSI | 0.81 | index beta |
| SPY ~ ACMR | 0.82 | index beta |
| SPY ~ CRWV | 0.60 | mid — less beta than the semis cohort |
| ACMR ~ CRWV | **0.86** | same complex — one bet |
| CRWV ~ AMKR | 0.81 | same complex |
| NVDU ~ NVDA | 1.000 | literally the same bet |
| AVGO ~ SPY | **0.41** | partly decoupled; AVGO ~ CRWV 0.33 |

**Effective N ≈ 1.5** for the batch: the 16 Dec bounce was a **single SPY-beta move** (SPY +1.10%, all names +1% to +14%). Counting six tickers as six signals would be the classic error. Only FBK (0.53) and AVGO (0.41) are structurally different bets — and AVGO is the sleeve's, not this desk's.

---

## ⚠️ Data caveats

- **Monitor RSI is a simple average, not Wilder** — BCC 17.4 vs **26.4**, WTM 14.5 vs **24.5**, FBK 9.2 vs **19.5** (widest gaps of the session). Monitor RSI discarded for all decisions.
- **The monitor's BCC "Entry: $65.53–$61.05" is stale** — BCC closed $55.52, the zone is 10–18% overhead. Ignore it.
- **Monitor's OPEN "Stop: $2.00" is a target, not a stop** — 8th consecutive session.
- **4% cap binds on every name**: at 1% risk ($73.27) a stop must be ≤25% of notional. GEV 1 sh = 2.6× cap, WTM 1 sh = 6.7× cap. Fractional sizing (0.38 sh GEV) is not tradeable.
- **The 16 Dec bounce was one bet.** ρ_SPY measured 0.53–0.86 across the batch — effective N ≈ 1.5.

---

## Desk conclusion

**Zero entries, zero new arms. Book stays flat at $7,326.71.**

What changed since the 16 Dec panel:

1. **UAL's stop was taken** — the sleeve exited 17 Dec @ $106.87, −$5.12 (−1.0R). The 0.23-ATR cushion was the tell.
2. **FBK's volume gate fired on a BUYER for the first time in 8 sessions** — 2.00x, closeLoc 79.5%, fresh 6m low $42.54. Upgraded NO TRADE → **SPRING WATCH**. Needs RSI(W) > 25 and the $44.55 gate.
3. **CRWV +14.35% reclaimed SMA20** — the biggest move on the board, but R1 0.84 at the only structural stop (0.81 ATR). Chasing.
4. **The gate is still closed — 8th session** — SPY $696.15, RSI(W) 36.1, below all MAs, needs **+3.15%** to SMA20 $718.06.
5. **AVGO's stop held** — $360.68, cushion 1.68 ATR from $329.40, +$1.59 on the sleeve.

**Nearest live conditions, in order:**
1. **SPY gate** — close > $718.06 (SMA20). Needs **+3.15%**.
2. **AVGO** — hold $329.40; cut early on close < $345; TP1 $381.91.
3. **FBK** — close > $44.55 on ≥1.2x + closeLoc upper third + RSI(W) > 25. **+2.4% away**.
4. **CRWV** — close > $47.47 on ≥1.5x + higher low above $44.71.
5. **ACMR** — re-arm only on close > $38.65 on ≥1.2x + closeLoc ≥ 66.7%.
6. **GEV** — green close > $730.62 on ≥1.5x. Unsizable at $767/share vs the $293 cap.
7. **OPEN** — close > $1.19 on >1.3x (needs +30%).

*Paper/planning levels only — no live orders placed by this agent.*
