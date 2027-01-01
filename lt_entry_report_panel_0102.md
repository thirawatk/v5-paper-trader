# 📊 LT DCA Review — Sat 02 Jan 2027

## Panel verdict

**VOO: WAIT — 0% pulled forward. Zone that failed: $670.49 (VAL). Next valid zone below: $645–660. Re-arm on a confirmed SOS close above $677.04.**
**VXUS: WAIT — 0% pulled forward. Re-read on a spring under $76.24 closing back above $76.48, or an SOS close above $79.20.**

Thorp scorecard: **VOO 18/40, VXUS 17/40** — both below the 20/40 threshold. Mechanical monthly DCA unchanged and correct for both legs. 3-0 WAIT on both legs today; no expert dissented on either ticker.

## Snapshot (501-bar 2y series, full-history Wilder RSI — NOT the monitor's 30-bar RSI)

| Ticker | Price | RSI | Trend | SMA50 | SMA100 | EMA200 | SMA200 | 52w high | DD | ATR | ATR % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VOO | $665.01 | 47.4 | bearish | $676.42 | $691.42 | $672.14 | $678.88 | $718.47 | -7.4% | $9.91 | 1.49% |
| VXUS | $77.28 | 41.6 | bearish | $80.15 | $83.19 | $81.46 | $83.21 | $88.62 | -12.8% | $1.00 | 1.29% |

⚠️ **Monitor RSI is wrong again**: its 30-bar Wilder read said VOO 60.7. Full-history seeded value is **47.4**. Act on 47.4. (Same artifact flagged 25 & 30 Dec.)

- VOO lost the **$670.49 VAL** on 12-30 (close-loc 0.27, 0.48x vol) and extended 12-31 to a $660.85 low (0.70x vol) — the shelf flipped from support to supply. Now below SMA50/100/200 and EMA200.
- VXUS sits **on** its 3m VPOC ($77.62) / 6m VPOC ($77.48) after -12.8%; 5 sessions of rising-volume distribution into the close (locs 0.85/0.94/0.26/0.14/0.32, vol 0.51→1.08x). 4.0% above the 52w low ($74.30) = under 4 ATR of room.
- Measured correlation (not asserted): VOO↔SPY 0.997, VXUS↔SPY 0.766, VOO↔VXUS 0.724 → **N_eff ≈ 1.2, one bet**, not two confirmations.

## Expert reviews

**E1 — Thorp edge (thorp-edge-evaluation): WAIT both, 0%**
- VOO: "discount, not edge" — no counterparty, no structural mispricing, no reason the pullback stops here. Best honest R: stop 2 ATR ($645.19) → SMA100 $691.42 = **R 1.33, p_be 42.9%**; to VAH $714.11 = R 2.48, p_be 28.8%. A stop at $660.85 is 0.42 ATR — inside noise, excluded. Score **18/40**.
- VXUS: RSI 41.6, price at the lower edge of a D-shaped 6m profile. R to $80.50 on a 2-ATR stop = 1.61 (p_be 38.3%), but price is only 4.0% above its 52w low so any 2-ATR stop sits **below** the tested low. Score **17/40**.
- Stress: 25% single-day crash = -$212 on an $850 VOO leg — survivable, no leverage, mechanical DCA keeps buying. Invalidation: two closes below **$660.85** (VOO) / **$75.14** (VXUS).

**E2 — Wyckoff 2.0: WAIT both, 0%**
- VOO: **no Phase C test — 12-30/31 is SOW continuation, not a spring.** No wide-range SOS bar (volume still <1.0x), RSI 47.4 not <30. $670.49 is now a Creek become supply. Re-arm only on a 2-move: test of $670.49–677.04 rejected by an SOS bar (wide, close upper third, ≥1.3x vol) → buy-stop above that bar's high. Alternative: close below $660.85 → Phase B markdown, next demand 3m VAL **$631.24** / swing-low cluster $631.24–632.14. Structural stop 3m VAL minus 1 ATR (~$622).
- VXUS: **Phase B accumulation, not C.** 3m b-shape (accumulation footprint) is the one bull datum, but no spring has printed (no needle below $76.24 closing back above $76.48). Triggers: (a) spring — low <$76.24 then close >$76.48 on an SOS bar → buy-stop at bar high, stop ~$74.10 (above 52w low $74.30), target 3m VAH $82.86 then 6m VAH $85.85; or (b) confirmed SOS close >$79.20 → stop $76.15, target $82.86. **Never trim — 10y insurance, every tranche stays 85/15.**

**E3 — Medallion patterns: WAIT both, 0%**
- VOO: setup is near-annual/routine, not rare. The only real sample on file is the -8..-5% DD bucket (n=394, median 12m +14.0%, P+ 86.5%, but 20.6% chance of a further >10% drop in 3m) — built on one regime, and the 3-month tail qualifies it. **Base rate for "VAL broken on falling volume" is unknown.** A low-conviction breach (0.48–0.70x vol) is the false-signal profile; break $673.55 swing low and $631.24 repricing (5.3% lower) is the path. EMA200×DD t=5.11 cell is in-sample, no holdout — treat t as severely optimistic after BH correction.
- VXUS: **base rate unknown; no usable analog sample.** Do not extrapolate VOO's bucket to a different, higher-vol, deeper-drawdown regime.
- Same late-Nov signal continuing — re-testing a rule on continuation is paying for the same bet twice. n_eff ≈ 1.2 measured. Short-horizon (1–3 ATR mean reversion) deserves the weight; the 12-month bucket is drift.

## Levels (per-leg ladders — never blended)

- **VOO** — Do not add at $665. No chase. Re-engage on a daily **SOS close above $677.04** (3m VPOC, wide range, close upper third, ≥1.3x 20d vol) → buy-stop above that bar's high, stop **$645.19** (2 ATR), targets $691.42 → $707.57 → $714.11. Alternative benign zone: **$645–660** (2 ATR below current, above the $631 VAL) — probe tier only on a reclaim bar. Invalidation: two daily closes below **$660.85**.
- **VXUS** — Uninvested for the trigger. Spring: low <$76.24 then close >$76.48 (SOS bar) → buy-stop at bar high, stop ~$74.10, targets $82.86 → $85.85. Or SOS close >$79.20 → stop $76.15. Invalidation: daily close below **$74.30** (52w low). Do not trim/reweight the 15% sleeve on any signal — that is the mandate.
- **Split (hard)**: every tranche, pulled or scheduled, is **85% VOO / 15% VXUS**. $1,000 = $850 / $150. $4,000 = $3,400 / $600. 0% is being pulled forward today on either leg.

## Sizing math

If Tay overrides and pulls a probe: 25% of one tranche at 85/15 → **$212.50 VOO / $37.50 VXUS** (of a $1,000 tranche). Not recommended today — 3-0 WAIT.

## Action checklist

- [ ] No additional tranche today (3-0 WAIT); monthly DCA executes as scheduled
- [ ] VOO: re-arm on SOS close >$677.04; stop $645.19 (2 ATR); invalidation 2 closes <$660.85
- [ ] VXUS: re-read on spring under $76.24 then close >$76.48, or SOS >$79.20; invalidation close <$74.30
- [ ] VXUS 15% sleeve unchanged — never trim for underperformance
- [ ] Re-check daily 04:30 ICT

*Generated 02 Jan 2027 from cron job e2e9a512dcf0 (LT entry monitor + 3-expert panel). Paper planning only — no orders placed.*
