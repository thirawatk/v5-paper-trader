# 📊 LT DCA Review — Fri 25 Dec 2026

## Panel verdict

**VOO: WAIT — 0% pulled forward. Scale-in zone $670.49–672.15.**
**VXUS: WAIT — 0% pulled forward. Re-read only on a daily close above $80.50.**

Scorecard (Thorp): **15/40** — below the 20 threshold: paper only, buy the index. The mechanical monthly DCA is unchanged and is the correct action for both legs today.

## Snapshot (501-bar full series, Wilder RSI seeded on full history)

| Ticker | Price | RSI | Trend | SMA50 | SMA100 | EMA200 | 52w high | DD | ATR | R (stop=VAL/EMA200, tgt=52w high) | p_be |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VOO | 680.68 | 56.9 | bullish | 679.03 | 692.86 | 672.15 | 718.47 | -5.3% | 10.83 | 3.71 (stop 670.49) | 21.2% |
| VOO | 680.68 | 56.9 | bullish | 679.03 | 692.86 | 672.15 | 718.47 | -5.3% | 10.83 | 4.43 (stop 672.15, 0.79 ATR) | 18.4% |
| VXUS | 78.50 | 47.2 | bearish | 80.62 | 83.55 | 81.62 | 88.62 | -11.4% | 1.09 | **0.74 (stop 74.30, tgt EMA200)** | 57.4% |

- VOO stop inside 1 ATR (0.79x on EMA200) — gap overshoot turns -1R into -2R+. The only valid-width stop is 2 ATR ($659.02) → R1 1.74, p 36.4%.
- VXUS: entry below its own stop references. Stop at 52w low $74.30 gives R1 0.74 < 1.0 — **structurally unprofitable regardless of win rate**.
- 6m volume profile: VOO VPOC $707.57 / VAH $714.11 / **VAL $670.49**; VXUS VPOC $86.86 / VAH $88.53 / **VAL $80.50** (price 1.83 ATR *below* VAL — overhead value).
- Measured correlation vs SPY: VOO 0.996 (20d) / 0.999 (60d) — moving VOO forward is index beta timing (1.0 effective bet). VXUS 0.791 / 0.905 — partial decoupling, N_eff ≈ 1.5, not 2 confirmations.

## Expert reviews (agree / disagree)

- **E1 Thorp edge — WAIT both.** No verified edge: no ≥100-trade sample, no out-of-sample; the "two" alerts are the same signal (below SMA100) restated. Cost of pulling forward ≈ 0, so the whole question is timing with no statistical base. Duplicate refs (EMA200 672.15 / SMA100 692.86) are ~6% / ~10% above position → R1 1.74 only on valid width.
- **E2 Wyckoff 2.0 — VOO ADD 60% (disagree), VXUS WAIT (agree).** VOO is a trend pullback to VAL after the Sep–Oct test; buy stop $682.00, stop $669.00, TP1 $707.57 VPOC, TP2 $714.11 VAH. VXUS: below every MA, no spring/no shelf — needs a reclaim of $80.50 then a hold test, buy stop $81.00, stop $79.40.
- **E3 Medallion — WAIT both (partially disagree on VOO).** ~15–25 independent 5% drawdown episodes since 1950 → n_eff far below the 300+ needed for t>3; forward returns only marginally above base rate. VOO 25–33% nudge is a noise-level signal; suggest stage-in $660–668 / $645–650, invalidated by close below $672 on ≥1.3x volume.

## Levels

- **VOO**: do not chase at $680.68 (SMA100 $692.86 overhead). Scale-in zone **$670.49–672.15** (VAL + EMA200 confluence, 0.13 ATR apart). Invalidation: two daily closes below $670.00. Probe tier only if a close reclaims $692.86.
- **VXUS**: no pull-forward. Re-read only on a close above **$80.50 (VAL)**; confirm with a hold-test above that level, then buy stop **$81.00**, stop **$79.40**, target $86.86 VPOC. Invalidation: daily close below $74.30 (52w low).
- **Split (hard)**: every tranche is 85% VOO / 15% VXUS — e.g. a $1,000 tranche = $850 / $150. 0% is being pulled forward today on either leg. Mechanical monthly DCA unchanged; the 15% VXUS sleeve is 10-year insurance and is not reduced, reweighted or reassigned for underperformance.

MEDIA:/root/.hermes/profiles/trader/scripts/lt_entry_report.md
