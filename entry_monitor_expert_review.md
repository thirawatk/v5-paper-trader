# 📡 Entry Monitor 3-Expert Review — 18 Dec 2026

| Ticker | Verdict | Action | Entry | Stop | TP1 | TP2 | Size |
|---|---|---|---|---|---|---|---|
| **FBK** | **MODIFIED — arm gate, not armed** (3/3) | RSI(W) 26.3 / 1.40x / closeLoc 83.6% all pass; close $44.40 is **$0.15 (0.11 ATR) below** the $44.55 gate | gate close > $44.55 | $42.54 | $46.30 | $48.20 | **0** |
| **ACMR** | **AGREE — no trade** (3/3) | Closed $41.39 through the gate but vol **0.99x fails**. R1 is now 0.04 at market — the trade only existed at $38.65 | — | $35.72 | $41.58 | $43.36 | **0** |
| **CRWV** | **AGREE — no trade** (3/3) | +9.44% on 1.10x, closeLoc 64.8% — second day, shrinking volume. Volume gate needs 1.5x | — | $44.71 | $56.93 | $60.00 | **0** |
| **MRVL** | **AGREE — no trade** (3/3) | +11.02%, closeLoc 98.2% but vol 1.08x, still 2.80% below SMA50 $181.64 | gate close > $181.64 | $158.77 | $207.03 | $225.00 | **0** |
| **AVGO** (sleeve) | **MODIFIED — HOLD past TP1, trail** (3/3) | Closed **$389.05, above TP1 $381.91**; 1.58 ATR SOS bar on 1.22x. Let the runner pay to TP2 | $353.27 (done) | **$329.40** | **TP1 hit** | $412.94 | 0.2144 sh · +$7.67 |
| **GEV** | **AGREE — no trade** (3/3) | $805.20, 1.95% below SMA50 $820.89 on 0.87x. Structurally unsizable at $293 cap | — | $671.79 | $814.00 | $869.93 | **0** |
| **MKSI** | **AGREE — plan retired** (3/3) | $217.62 is 3.72% ABOVE the $209.53 dip entry. R1 0.39 there; no re-arm | — | $191.86 | $216.40 | $229.76 | **0** |

**Session:** 04:30 ICT Fri 18 Dec 2026 · last completed US session = **Thu 17 Dec 2026** (broad +3% to +12% risk-on). · **Book: FLAT, 0 positions**, cash **$7,326.71** · 1% risk unit **$73.27** · 4% single-name cap **$293.07**.
**Sleeve (job 6282d2f46c82 owns it):** capital $1,013.38 (peak $1,023.62) — **1 open** — AVGO 0.2144 sh @ $353.27, **+$7.67 (+10.13%)**.

**Regime gate: OPEN — first close above SMA20 in 9 sessions.**
SPY $719.14 (+3.30%), SMA20 $717.51 (**+0.23%**), SMA50 $742.93 (−3.20%), EMA200 $748.42 (−3.91%), RSI(W) 48.0, ATR $13.65 (1.90%), closeLoc **99.3%**, vol **1.15x**.
Sequence: 14 Dec closeLoc 0.7% (capitulation) → 15 Dec 0.9% @1.25x → 16 Dec +1.10% closeLoc 77.3% → **17 Dec +3.30% closeLoc 99.3%**. Gate **OPEN for 1 session only** — and 1.15x is **not a volume event**.

> **Position authority:** `POSITIONS = {}` — this desk holds nothing. AVGO is the **sleeve's** position, analysed here, exited by job 6282d2f46c82. **UAL closed 17 Dec** @ $106.87 (−$5.12) — no stop trail exists for a position that is gone.

---

## 🔢 Arithmetic verified before the panel

Wilder-seeded RSI14/ATR14 on 6 months of daily bars. The monitor's RSI is a simple average and is discarded.

| Ticker | Monitor RSI | Verified RSI(W) | ATR14 | ATR% | closeLoc | vol |
|---|---|---|---|---|---|---|
| FBK | 13.8 | **26.3** | $1.41 | 3.18% | 83.6% | 1.40x |
| ACMR | 45.8 | **46.9** | $3.30 | 7.97% | 88.9% | 0.99x |
| CRWV | 58.9 | **53.5** | $5.22 | 10.11% | 64.8% | 1.10x |
| MRVL | 71.1 | **58.6** | $12.91 | 7.31% | 98.2% | 1.08x |
| AVGO | 75.1 | **67.0** | $19.36 | 4.98% | 97.3% | 1.22x |
| GEV | 58.7 | **54.7** | $46.09 | 5.72% | 58.4% | 0.87x |
| MKSI | 62.6 | **55.7** | $13.13 | 6.03% | 67.0% | 1.07x |
| SPY | — | **48.0** | $13.65 | 1.90% | 99.3% | 1.15x |

| Plan | Recompute | Verdict |
|---|---|---|
| FBK gate $44.55 / stop $42.54 / TP1 $46.30 | R1 **0.87** (p_be 53.5%), stop **1.42 ATR** | **R1 < 1.0 — structurally unprofitable at the gate level** |
| ACMR $38.65 / stop $36.06 / TP1 $41.58 | R1 **1.13** (p_be 46.9%), stop **0.79 ATR** | Gate passes on price, FAILS on volume; stop sub-1-ATR |
| ACMR at market $41.39 / stop $36.06 | R1 **0.04** (p_be 96.6%) | The trade only existed at $38.65 — it is gone |
| CRWV $51.61 / stop $46.50 / TP1 $56.93 | R1 **1.04** (p_be 49.0%), stop **0.98 ATR** | Sub-1-ATR stop; volume gate failed 1.10x |
| MRVL $181.64 / stop $158.77 / TP1 $207.03 | R1 **1.11** (p_be 47.4%), stop **1.77 ATR** | Geometry ok at the gate; price not there |
| AVGO fill $353.27 / stop $329.40 / TP1 $381.91 | R1 **1.20** (p_be 45.5%), stop **1.23 ATR** | Valid at fill — **TP1 now hit** |
| GEV $730.62 / stop $684.66 / TP1 $814.00 | R1 **1.81** (p_be 35.5%), stop 1.00 ATR | Unreachable: entry 9.26% below price, cap binds |
| MKSI $209.53 / stop $191.86 / TP1 $216.40 | R1 **0.39** (p_be 72.0%) | Plan retired; price 3.72% above the dip entry |

**Rule applied:** R1 ≥ 1.0 is necessary, not sufficient. A stop inside one ATR is not a stop.

---

## 🟡 FBK — C $44.40 (+2.05%) — MODIFIED: three of four gate legs armed

Open $43.16 / high $44.71 / low $43.16, closeLoc **83.6%**, vol **1.40x**, RSI(W) **26.3**, ATR $1.41.
15 Dec −3.45% @1.76x closeLoc low → 16 Dec +1.66% @2.00x closeLoc 79.5% (fresh 6m low $42.54 rejected) → 17 Dec +2.05% @1.40x closeLoc 83.6%.
Prior gate: close **> $44.55** AND vol ≥1.2x AND closeLoc ≥66.7% AND RSI(W) >25.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **WATCH, not armed** | R1 0.87 (p_be 53.5%) at the gate level — payoff is still short. Stop 1.42 ATR is now a real stop, not a noise stop |
| Wyckoff | **WATCH — spring + test intact** | 16 Dec spring signature (new 6m low $42.54 on 2.00x, 79.5% close). 17 Dec is the test, RSI 26.3 still deeply oversold. Target HVN $49.4 / SMA20 $48.96 |
| Medallion | **STAND ASIDE — closest real setup** | Volume gate + close location both PASS and point the same way (buyer). False-signal 4.5/10 — best in the batch. But $44.40 is −0.11 ATR sub-gate; an observation is not a signal |

**FINAL — FBK: not armed, but one close away. 3/3 agree.**

- **Three of four legs now pass** — RSI(W) 26.3 (>25), vol 1.40x (≥1.2x), closeLoc 83.6% (≥66.7%). Only the **close > $44.55** is missing, by **$0.15 = 0.11 ATR**.
- Arm condition at the gate: **R1 0.87 (p_be 53.5%)** — the payoff is *below* 1.0 at that level, so even if it triggers the size is small (4% cap = ~6.5 sh, $290, risks ~$13).
- Stop $42.54 = 1.42 ATR — a legitimate stop, unlike the 0.68 ATR one flagged on 16 Dec.
- **If $44.55 prints tonight on ≥1.2x, the desk arms; otherwise it waits and re-checks Monday.**

---

## 🔴 ACMR — C $41.39 (+7.59%) — AGREE, no trade, 3/3

High $41.83 / low $38.89, closeLoc 88.9%, vol **0.99x**, RSI(W) 46.9, ATR $3.30, SMA20 $41.39 (exactly at it), SMA50 $47.80.
Closed $41.39 — **above** the $38.65 re-arm gate on price — but volume **0.99x fails** the ≥1.2x test.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | At $41.39 the R1 has collapsed to **0.04** (p_be 96.6%) against a $36.06 stop. The trade only existed at $38.65. Stop 0.79 ATR = noise |
| Wyckoff | **NO TRADE** | Wide-range up bar on **0.99x through the $41.52 ceiling** = liquidity-vacuum drift, not SOS. 5 panels of shortening of thrust; only valid stop is the 6m low $35.72 (1.72 ATR) |
| Medallion | **REJECT — 9.5/10** | **5 panels, 4 stop revisions = institutionalised curve-fitting.** Vol gate direction-blind; +7.59% on sub-average volume is short-covering |

**FINAL — ACMR: no trade. 3/3. Gate stays dead until volume arrives.**

- Re-arm: close **> $38.65 on ≥1.2x AND closeLoc ≥66.7%** → stop $36.06 (0.79 ATR — sub-minimum), TP1 $41.58.
- Price is now 6.62% above the gate — **the level has been run without volume twice.**
- Five panels, four stop revisions ($38.55 → $37.60 → $36.95 → $36.06): the desk's clearest curve-fit signal. Do not re-open on price alone.

---

## 🔴 CRWV — C $51.61 (+9.44%) — AGREE, no trade, 3/3

closeLoc 64.8%, vol **1.10x**, RSI(W) 53.5, ATR $5.22 (10.11%), SMA50 $53.66 (+3.97%), SMA20 $45.85.
Two consecutive legs: 16 Dec +14.35% @1.18x closeLoc 93.1% → 17 Dec +9.44% @1.10x closeLoc 64.8%.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 1.04 (p_be 49.0%) on a stop 0.98 ATR away — inside one ATR = noise. Vol gate needs 1.5x, got 1.10x |
| Wyckoff | **NO TRADE** | Volume **shrinking** on the second push (1.18x → 1.10x) into SMA50 $53.66 = shortening of thrust. No higher low above $44.71 |
| Medallion | **REJECT — 7.0/10** | closeLoc 64.8% fails. Highest correlation to the semis block (ρ 0.849–0.880) — a leveraged beta print, not an independent signal |

**FINAL — CRWV: no trade. 3/3. Two-day +25% run already priced the move.**

- Gate: close > $47.47 **on ≥1.5x** — price cleared, volume did not. 1.10x is a third of the required expansion.
- Next valid structure stop is $44.71 (1.32 ATR) — that would give R1 ~0.50 at $51.61. Worse payoff than the sub-1-ATR version.
- First resistance = SMA50 $53.66, **+3.97% overhead**. Chasing a 25% two-day move into overhead supply is the definition of no edge.

---

## 🔴 MRVL — C $176.68 (+11.02%) — AGREE, no trade, 3/3

closeLoc **98.2%** (closed at the high), vol **1.08x**, RSI(W) 58.6, ATR $12.91, SMA50 $181.64 (+2.80% overhead), SMA20 $147.42, 6m low $117.80.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 1.11 (p_be 47.4%) only at the $181.64 gate — price is not there. Entry at market gives no defined stop |
| Wyckoff | **NO TRADE** | Single +11% bar, closeLoc 98.2% — right shape, but vol 1.08x is below the >1.2x SOS threshold. One bar does not make a phase; Phase B into overhead supply |
| Medallion | **WATCH ONLY — 5.0/10** | vol 1.08x fails (not a volume event); ρ_SPY 0.894 — it is the index's beta with the first SMA50 test directly overhead |

**FINAL — MRVL: no trade. 3/3. Needs a second bar.**

- Gate: **close > $181.64 (SMA50) on ≥1.2x** → entry $181.64, stop $158.77 (1.77 ATR), TP1 $207.03, TP2 $225.00, R1 1.11.
- **+2.80% (0.38 ATR) to the gate** — nearest structure test on the board after GOOG's SMA20 and NVDA's SMA20.
- Do not chase +11.02% into the 50-day line at 1.08x volume.

---

## 🟢 AVGO (sleeve) — C $389.05 (+7.87%) — MODIFIED: HOLD past TP1, trail

closeLoc **97.3%**, vol **1.22x**, RSI(W) 67.0, ATR $19.36, SMA100 $353.38, EMA200 $368.60.
Sleeve: 0.2144 sh @ $353.27 · stop $329.40 · TP1 **$381.91 (hit)** · TP2 $412.94 · risked $5.12 · **+$7.67 (+10.13%, 1.50R)**.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **HOLD + trail** | +1.50R locked notional; stop 3.08 ATR away (18.1% cushion). Trail to $360.01 (1.5 ATR below) → locks ≥+$2.43. Exit at TP1 leaves 2.5R unclaimed |
| Wyckoff | **HOLD — 17 Dec is an SOS** | closeLoc 97.3% + vol 1.22x + +7.87% through TP1 = confirmed sign of strength. Phase D/E markup. Stop 329.40 structural; tighten only after a close above $400 |
| Medallion | **CONTINUATION, not exhaustion** | RSI(W) 67.0 < 70 — no exhaustion print. 1.58 ATR bar, not a >2 ATR blow-off. False-signal 2.0/10, the batch's cleanest bar. No add: cap/risk already used |

**FINAL — AVGO: HOLD past TP1, trail to protect. 3/3. Sleeve job 6282d2f46c82 executes.**

- **TP1 $381.91 was taken by the close ($389.05, +1.87% above).** The three experts do NOT recommend selling into the SOS bar.
- Hard stop stays **$329.40** (3.08 ATR below, 18.1% cushion).
- Trail proposal: **$360.01 = 1.5 ATR below $389.05** → locks ≥ +$2.43 if stopped, keeps TP2 $412.94 (+6.14%, 1.23 ATR) live.
- Cut-early rule from 17 Dec ($345) is moot — now 2.44 ATR below the close.
- **No add** — the sleeve holds one name; the 4% cap and the $5.12 risk unit are already committed.

---

## 🔴 GEV — C $805.20 (+4.97%) — AGREE, no trade, 3/3

closeLoc 58.4%, vol 0.87x, RSI(W) 54.7, ATR $46.09, SMA50 $820.89 (**+1.95% overhead**), SMA20 $748.96, 6m low $671.79.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | R1 1.81 (p_be 35.5%) looks good at the $730.62 trigger — but that entry is 9.26% BELOW spot and never filled. At market: no defined stop |
| Wyckoff | **NO TRADE** | Reclaimed SMA20 on 0.87x — volume below average, not a liquidity event. SMA50 $820.89 is the first supply shelf |
| Medallion | **NO TRADE** | Gate did not fire: vol 0.87x < 1.5x. 0.19 ATR to SMA50. Unsizable at $805 vs $293 cap (0.36 sh) |

**FINAL — GEV: no trade. 3/3. Structurally unsizable on this desk.**

- The binding constraint remains **$805/share vs the $293 cap** — even a perfect entry sizes to 0.36 sh.
- Trigger (unchanged): green close **> $730.62 on ≥1.5x** — but price is 9.26% above it, so the trigger is stale. Rebuild the plan only if it retreats or reclaims SMA50 $820.89 on ≥1.2x.

---

## 🔴 MKSI — C $217.62 (+5.99%) — AGREE, plan retired, 3/3

closeLoc 67.0%, vol 1.07x, RSI(W) 55.7, ATR $13.13, SMA50 $209.53, SMA20 $200.72.

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **NO TRADE** | Plan retired. At $209.53 the R1 was 0.39 (p_be 72.0%); price is now **3.72% above that entry** — the level is gone |
| Wyckoff | **NO TRADE** | Phase B bounce, 1.07x. 20d high $229.76 is the ceiling; no SOS bar |
| Medallion | **NO TRADE — 8/10** | Volume gate did not fire (1.07x). One-bar bounce above SMA20; no statistical support |

**FINAL — MKSI: no trade. 3/3. The monitor's "MKSI STOP ZONE $217.62" strip is a stale mislabel — ignore it.**

---

## ⚖️ Effective bets — measured, not asserted

| Pair | ρ (10d) | Reading |
|---|---|---|
| SPY ~ NVDA | **0.923** | index beta |
| SPY ~ MRVL | 0.894 | index beta |
| SPY ~ GOOG | 0.872 | index beta |
| SPY ~ ACMR | 0.861 | index beta |
| SPY ~ AMZN | 0.830 | index beta |
| SPY ~ MKSI | 0.797 | index beta |
| SPY ~ RDDT | 0.766 | index beta |
| SPY ~ FBK | **0.726** | **no longer the decoupler it was (0.53 on 16 Dec)** |
| SPY ~ GEV | 0.721 | index beta |
| SPY ~ CRWV | 0.662 | mid-beta |
| SPY ~ AVGO | **0.595** | most decoupled of the traded names |
| AVGO ~ CRWV | 0.453 | — |
| ACMR ~ CRWV | **0.880** | same complex — one bet |
| CRWV ~ MRVL | 0.849 | same complex — one bet |

**Effective N = 2.28 for the 13 names** (eigenvalues [8.36, 1.42, 1.08, 0.90, 0.41, …]).
λ₁ = 8.36 = **64.3% of variance** = one SPY/mega-cap-beta factor. The 17 Dec move (+3% to +12%, SPY +3.30%) was **that one factor**. Counting the six movers as six signals would be the classic error.

**FBK is no longer a clean decoupler**: ρ 0.53 on the 16 Dec window, **0.726** now. Its 15–17 Dec bounce was part of the same risk-on bid, not an independent spring.

---

## ⚠️ Data caveats

- **Monitor RSI is a simple average** — FBK 13.8 vs **26.3** Wilder, NVDA 41.2 vs 43.8, GEV 58.7 vs 54.7, MKSI 62.6 vs 55.7. Monitor RSI discarded for all decisions. FBK's "13.8" would have read as deep oversold; Wilder says 26.3 — the floor has been crossed.
- **The monitor's "MKSI STOP ZONE $217.62" block is a stale mislabel** from the retired plan — no position exists.
- **Monitor's OPEN "Stop: $2.00" is a target, not a stop** — 9th consecutive session. OPEN $1.00, RSI(W) 36.8, vol 0.64x, trigger $1.19 needs +19%.
- **The SPY gate opened on 1.15x — not a volume event.** 14:30 closeLoc 0.7% (14 Dec) → 99.3% (17 Dec) is a 3-session reversal; only one of them had >1.2x volume.
- **4% cap binds on every name**: at 1% risk ($73.27) a stop must be ≤25% of notional. GEV 1 sh = 2.7× cap, WTM 1 sh = 6.8× cap, AVGO 1 sh = 1.3× cap. Fractional sizing is not tradeable.
- **FBK R1 0.87 is below 1.0 at the gate** — even if armed, the breakeven win rate is 53.5%. This is a small-size watch, not a conviction entry.

---

## Desk conclusion

**Zero entries, zero new arms. Book stays flat at $7,326.71.**

What changed since the 17 Dec panel:

1. **SPY closed above SMA20 for the first time in 9 sessions** — $719.14, +3.30%, closeLoc 99.3%. Gate OPEN for one session, on a **1.15x** (non-event) volume.
2. **FBK now passes 3 of 4 gate legs** — RSI(W) 26.3 (>25), 1.40x, closeLoc 83.6%. Only the $44.55 close is missing, by **0.11 ATR**.
3. **AVGO's sleeve took TP1** — close $389.05, +1.87% above $381.91, an SOS bar (1.22x, closeLoc 97.3%). Panel says **hold for TP2, trail to $360.01**.
4. **ACMR closed through its gate on price but failed on volume (0.99x)** — the level is spent; at market R1 is 0.04.
5. **CRWV and MRVL both printed wide-range up bars on <1.1x volume** — selling into those bars counts as shortening of thrust, not confirmation.
6. **FBK is no longer a decoupler** — ρ_SPY 0.726, up from 0.53. Effective N for the batch = **2.28**, not 13.

**Nearest live conditions, in order:**

1. **FBK arm gate** — close **> $44.55 on ≥1.2x**, closeLoc ≥66.7%, RSI(W) >25. **+0.34% (0.11 ATR) away** — the closest name on the board.
2. **AVGO** — hold $329.40, trail to $360.01, TP2 $412.94. Sleeve job executes.
3. **MRVL** — close **> $181.64 on ≥1.2x** (SMA50 reclaim). **+2.80% away**.
4. **NVDA** — close **> $139.63** (SMA20 reclaim). **+1.35% away**.
5. **GOOG** — close **> $275.79** (SMA20 reclaim). **+0.18% away** (0.05 ATR).
6. **CRWV** — close **> $53.66** (SMA50) on ≥1.5x. **+3.97% away**.
7. **ACMR** — re-arm only on close **> $38.65 on ≥1.2x** + closeLoc ≥66.7%. Price is 6.62% above it — level spent.
8. **AVGO** — TP2 $412.94 (+6.14%).

*Paper/planning levels only — no live orders placed by this agent.*
