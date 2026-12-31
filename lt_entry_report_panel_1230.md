# 📊 LT DCA Review — Wed 30 Dec 2026

## Panel verdict

**VOO: WAIT — 0% pulled forward. Scale-in zone $670.49–672.15 (VAL + EMA200, 0.64 ATR below).**
**VXUS: WAIT — 0% pulled forward. Re-read only on a daily close above $80.50 (VAL / SMA50).**

Thorp scorecard **21/40** — 20–24 band = paper/small size only. Mechanical monthly DCA is unchanged and is correct for both legs today.

## Sizing math: 85/15 split is driven by VOO, not by blowing up both legs

The panel split 2-1: Thorp wanted a 25% VOO probe, Wyckoff and Medallion both said 0%. And VXUS is not a separate bet: VOO↔SPY 0.996, VXUS↔SPY 0.79 (20d) / 0.905 (60d) → **N_eff ≈ 1.1, one bet**.

Two coherent options, pick one:
- **A (desk consensus, 2 of 3):** 0% pulled forward. Mechanical DCA buys both legs as scheduled.
- **B (Thorp dissent):** one 25%-of-a-tranche probe on VOO only — a $1,000 tranche gives **$212.50 VOO / $37.50 VXUS** = 85/15. Never deploy VOO size onto the VXUS sleeve for any reason other than the split.

## Snapshot (501-bar series, Wilder RSI seeded on full history)

| Ticker | Price | RSI | Trend | SMA50 | SMA100 | EMA200 | 52w high | DD | ATR | ATR | dist to shelf |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VOO | 676.87 | 55.9 | neutral | 677.93 | 692.28 | 670.32 | 718.47 | -5.8% | 10.29 | 1.5% | 0.64 ATR above $670.49 |
| VXUS | 77.97 | 39.0 | bearish | 80.39 | 83.38 | 81.92 | 88.62 | -12.0% | 1.04 | 1.3% | 2.43 ATR below $80.50 |

- VOO: RSI 55.9 is not exhaustion; price is flat on SMA50; 6m profile VAL $670.49 / VPOC $707.57 / VAH $714.11.
- VXUS: price below all four MA levels, RSI 39 not oversold; 6m VAL $80.50 now overhead value; profile VPOC $86.86.

## Expert reviews (agree / disagree)

- **E1 Thorp — VOO ADD 25% (dissents), VXUS WAIT.** "Discount, not edge." VOO is a shallow −5.8% dip, not the Nov 21 −11.5%/RSI 29.5 setup; cash drag in ~$29k SGOV is real but the timing edge is unmeasurable. Honest-width sanity check: R1 6.52 at a $670.49 stop is a fitted number (both readings here are 0.62× ATR → below 1.0× ATR, rejected). At 2 ATR ($656.29) R1 2.02, p_be 33.1%. VXUS R1 0.66 at a $74.30 stop — **R1 < 1.0, structurally unprofitable regardless of win rate**. Scorecard 21/40.
- **E2 Wyckoff — WAIT both.** VOO is a Creek being approached, not tested: no SOS bar (yesterday -0.35%), no spring (Nov low $635.54 is 5.5 ATR above the 52w low), so no trigger; the $670.32/$670.49 confluence shelf is 0.64 ATR below price and the test is **owed**. VXUS is a vacuum — nothing under it down to $75.38, no shelf, no spring. Reclaim of $80.50 then a hold test is the only thing that flips it.
- **E3 Medallion — VXUS SKIP (agree), VOO WAIT (agrees with Wyckoff).** VOO sits in the −8..−5% drawer bucket: n=394, median 12m +14.0%, 86.5% P(positive), **20.6% chance of a further >10% drop in 3m** — one bucket deep, and the ~1pt median lift over the −3..0% row is noise. No validated "below SMA100" sample exists; the EMA200×DD 4–7% cell (t=5.11) is in-sample, single-regime, no holdout. VXUS has **no sample** at all and the on-file RSI<30 study had 0/7 non-US markets confirming, t≈1.0. Same bet: N_eff ≈ 1.1.

## Levels

- **VOO**: no chase at $676.87. Scale-in zone **$670.49–672.15**; first add needs a *test* — a daily close holding back above $670.00 after touching it (or a wide-range close reclaiming $692.28 = optional top-up tier). If the pull-forward is taken, cap at **25% of a tranche** and use the 2 ATR stop **$656.29**, not a stop pinned on $670.49. Invalidation: **two daily closes below $670.00**, or a close below $672 on ≥1.3× 20d volume *with* a lower-third close.
- **VXUS**: uninvested for the trigger. Re-read only on a **daily close above $80.50 (VAL)**, then a hold test, then buy-stop **$81.00** / stop **$79.40** / target $86.86 VPOC. Invalidation of any long read: daily close below **$74.30** (52w low). Do not trim or reweight the 15% sleeve on any signal — that is the mandate.
- **Split (hard)**: every tranche, pulled or scheduled, is **85% VOO / 15% VXUS**. $1,000 = $850 / $150. $4,000 = $3,400 / $600. 0% is being pulled forward today on either leg under the consensus.
- **Conflict to note publicly**: from this point on the next scheduled monthly DCA is unchanged and buys both legs at their normal weights.

## Action checklist

- [ ] No additional tranche today (consensus); monthly DCA executes as scheduled
- [ ] VOO: watch $670.00–670.49 test; scale-in $670.49–672.15; invalidation 2 daily closes < $670.00
- [ ] VOO optional probe: 25% of one tranche, 85/15 split, stop $656.29 (2 ATR), p_be 33.1%
- [ ] VXUS: re-read on close > $80.50, then hold test; 15% sleeve unchanged
- [ ] Re-check daily 04:30 ICT

*Generated 30 Dec 2026 from cron job e2e9a512dcf0 (LT entry monitor + 3-expert panel). Paper planning only — no orders placed.*
