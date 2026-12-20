# Stage-1 → 3-Expert → V5 Signal Sleeve — 2026-12-17

**Board:** 8 signals (Russell 2000 + S&P 500), bar date 2026-12-16
**CSV:** `/root/.hermes/profiles/trader/scripts/stage1_signals_2026-12-17.csv`
**Sleeve:** $1,000 · 0.5% risk per name ($5) · max 3 orders
**Open sleeve position (read-only):** AVGO (entry 2026-12-15 @ 353.27) — UAL stopped 2026-12-17 @ 106.87 (−1.0R, −$5.12)

---

## 1. Board — all 8 stage-1 signals

| Ticker | Universe | Close | Day % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | DD% | Bar high | Bar low | Vol ratio | MACD hist |
|--------|----------|-------|-------|-------|------|-------|-------|--------|-----|----------|---------|-----------|-----------|
| SMCI | Russell 2000 | 23.04 | +9.25 | 43.4 | 6.9 | 23.41 | 29.08 | 32.29 | −55.2 | 23.17 | 21.73 | 0.94 | 0.09 |
| POWI | Russell 2000 | 43.18 | +7.63 | 51.3 | 4.9 | 41.89 | 44.35 | 52.59 | −52.6 | 43.57 | 40.90 | 1.04 | 0.05 |
| CEG | S&P 500 | 252.00 | +4.01 | 51.4 | 4.3 | 245.13 | 259.64 | 273.44 | −33.4 | 253.44 | 244.18 | 1.20 | 0.25 |
| TRMB | S&P 500 | 55.48 | +7.52 | 51.8 | 2.7 | 54.05 | 57.45 | 59.97 | −32.6 | 56.93 | 53.13 | 2.13 | 0.07 |
| AMD | S&P 500 | 454.45 | +9.30 | 49.6 | 6.6 | 441.19 | 498.96 | 443.72 | −31.0 | 460.44 | 429.73 | 0.87 | 2.13 |
| ROG | Russell 2000 | 120.63 | +3.71 | 48.5 | 4.2 | 119.33 | 127.96 | 125.26 | −28.6 | 120.63 | 118.10 | 0.88 | 0.09 |
| MDT | S&P 500 | 94.45 | +0.18 | 47.6 | 2.5 | 95.15 | 96.17 | 91.26 | −11.1 | 95.33 | 93.30 | 0.99 | 0.04 |
| EQIX | S&P 500 | 1034.40 | +1.39 | 56.1 | 2.6 | 1000.85 | 1009.12 | 1000.99 | −8.4 | 1038.47 | 1008.55 | 0.88 | 2.60 |

**Pre-analysis filters:** no GOOG/GOOGL pair on the board; max one-session move +9.30% (AMD) so no M&A spike check triggered; no takeover targets or announced acquirers identified. All 8 names kept.

**Computed order geometry** (buy_stop = bar_high + 0.05, stop = bar_low − 0.10, recomputed independently):

| Ticker | buy_stop | stop | risk/sh | TP1 | TP2 | stop/ATR | Close location | Shares at $5 risk |
|--------|----------|------|---------|-----|-----|----------|----------------|-------------------|
| SMCI | 23.22 | 21.63 | 1.59 | 25.13 | 27.20 | 1.01 | 0.91 | 3.14 |
| POWI | 43.62 | 40.80 | 2.82 | 47.00 | 50.67 | 1.32 | 0.85 | 1.77 |
| CEG | 253.49 | 244.08 | 9.41 | 264.78 | 277.01 | 0.86 | 0.84 | 0.53 |
| **TRMB** | **56.98** | **53.03** | **3.95** | **61.72** | **66.85** | **2.62** | **0.62** | **1.27** |
| AMD | 460.49 | 429.63 | 30.86 | 497.52 | 537.64 | 1.03 | 0.80 | 0.16 |
| ROG | 120.68 | 118.00 | 2.68 | 123.90 | 127.38 | 0.53 | 1.00 | 1.87 |
| MDT | 95.38 | 93.20 | 2.18 | 98.00 | 100.83 | 0.92 | 0.57 | 2.29 |
| EQIX | 1038.52 | 1008.45 | 30.07 | 1074.60 | 1113.69 | 1.10 | 0.86 | 0.17 |

---

## 2. Expert verdicts

### Thorp edge-evaluation

| Ticker | Verdict | Reason |
|--------|---------|--------|
| SMCI | NO-TRADE | +9.3% on 0.94 volume inside −55% DD below all MAs; stop 1.01 ATR clips exactly where noise lives; dead-cat bounce, no inefficiency |
| POWI | NO-TRADE | R/ATR 1.32 survivable but −52.6% DD under EMA200/SMA50; a one-day rebound with no structural edge |
| CEG | NO-TRADE | R 9.41 → stop 0.86 ATR (sub-1 ATR) and 1 share exceeds the $5 risk budget; below SMA50/EMA200 |
| **TRMB** | **BUY** | Only name with an intact 2.62-ATR stop, volume confirmation (2.13×), and $3.95/share risk that fits the $5 budget |
| AMD | NO-TRADE | R 30.86; vol 0.87 on a +9.3% day; below SMA50 in a −31% DD |
| ROG | NO-TRADE | Stop 0.53 ATR; vol 0.88; below EMA200/SMA50; no volume confirmation |
| MDT | NO-TRADE | Stop 0.92 ATR; vol 0.99; below SMA20/SMA50; +0.18% is not a signal |
| EQIX | NO-TRADE | Strongest structure but R 30.07 fails the $5/order budget; vol 0.88 |

*Highest conviction: TRMB. Rest rejected on 1-ATR stop floor, $5 risk cap, or lone green day on sub-1 volume.*

### Wyckoff 2.0

| Ticker | Verdict | Reason |
|--------|---------|--------|
| SMCI | NO-TRADE | −55% DD, price below all value proxies; +9.25% on 0.94 vol = no demand / shortening of thrust; buy-stop chases a markdown bounce |
| POWI | NO-TRADE | Spring off the low on 1.04 vol but close 2.6% below SMA50 and 17.9% below EMA200; R:R unproven in a downtrend |
| CEG | NO-TRADE | Valid SOS candle on 1.20 vol, but stop 0.86 ATR too tight and 1 share risks $9.41 > $5 cap |
| **TRMB** | **BUY** | Best structure: above SMA20 (54.05), reclaiming toward SMA50, +7.52% SOS bar on 2.13 vol (real initiative), 2.62 ATR stop clears noise |
| AMD | NO-TRADE | Only name above EMA200 with positive MACD but +9.30% came on 0.87 vol (divergence) and risk/share $30.86 exceeds $5 cap |
| ROG | NO-TRADE | Buy-stop above bar_high chases a 3.71% bar on 0.88 vol into SMA50 resistance; stop 0.53 ATR far too tight |
| MDT | NO-TRADE | Below SMA20/SMA50; +0.18% on 0.99 vol is no-demand drift; stop 0.92 ATR too tight |
| EQIX | NO-TRADE | Strongest value context (above all proxies, MACD 2.60) but +1.39% on 0.88 vol is a no-demand pause; R 30.07 exceeds cap |

*TRMB is the only valid SOS trigger — volume-confirmed breakout with a 2.62 ATR stop and R:R to 2.5R.*

### Medallion pattern recognition

| Ticker | Verdict | Reason |
|--------|---------|--------|
| SMCI | NO-TRADE | +9.25% on 0.94× below SMA20, EMA200 −28.6%: single-bar squeeze, not confirmation |
| POWI | NO-TRADE | vol 1.04 barely over gate, still below SMA50/EMA200; no independent second signal |
| CEG | NO-TRADE | Cleanest volume setup (1.20, hist 0.25) but stop 0.86 ATR and 1 share risks $9.41 > $5 cap |
| TRMB | NO-TRADE | Only real volume event (2.13×) but close at 62% of range = mid-range rejection; stop 2.62 ATR fails the quality gate |
| AMD | NO-TRADE | +9.30% on 0.87× below SMA50; MACD 2.13 is a lagging artifact of one gap; 0.5% lot = 0 shares |
| ROG | NO-TRADE | Closed at bar_high on 0.88× vol; stop 0.53 ATR too tight and unconfirmed |
| MDT | NO-TRADE | +0.18% with close at 57% of range, below SMA20; no impulse to trade |
| **EQIX** | **BUY** | +1.39% on 0.88× is weak, but price above SMA20/50/EMA200, hist 2.60, RSI 56, stop 1.10 ATR; only name with trend structure intact |

*EQIX is the only name outside the semis/AI cluster with trend confirmation. Reject the rest: single-bar bear-market bounces in three correlated clusters.*

---

## 3. Consensus

| Ticker | Thorp | Wyckoff | Medallion | Votes | Final | Override |
|--------|-------|---------|-----------|-------|-------|----------|
| SMCI | NO | NO | NO | 0/3 | NO | — |
| POWI | NO | NO | NO | 0/3 | NO | — |
| CEG | NO | NO | NO | 0/3 | NO | — |
| **TRMB** | **BUY** | **BUY** | NO | **2/3** | **BUY — order armed** | none |
| AMD | NO | NO | NO | 0/3 | NO | — |
| ROG | NO | NO | NO | 0/3 | NO | — |
| MDT | NO | NO | NO | 0/3 | NO | — |
| EQIX | NO | NO | **BUY** | 1/3 | NO | none — 1 vote, no override |

**No overrides were applied.** TRMB clears the ≥2-of-3 bar. Medallion's TRMB objection (close at 62% of range) is factually correct — the close location is mid-range, not upper-third — but the bar is a +7.52% SOS candle on 2.13× volume closing above its own open and above SMA20, which is the Wyckoff trigger condition the sleeve's buy-stop geometry is built on; the dissenting vote is recorded, not suppressed.

**One standing constraint the panel did not resolve:** CEG (risk $9.41) and EQIX (risk $30.07) both require more than the $5 per-order risk budget for even one share, and AMD ($30.86) is worse. The $150/coin-style sizing floor does not exist in this sleeve — it is a flat 0.5% of $1,000 = $5. Names above ~$500 share price cannot be expressed in this sleeve at all; EQIX is structurally untradeable regardless of its MEDALLION vote. Not a policy change today — logged for Tay.

---

## 4. Orders placed (1)

| Ticker | buy_stop | stop | TP1 | TP2 | risk/sh | shares at $5 | stop/ATR | risk $ |
|--------|----------|------|-----|-----|---------|--------------|----------|--------|
| TRMB | 56.98 | 53.03 | 61.72 | 66.85 | 3.95 | 1.27 (1 sh = $3.95) | 2.62 | 0.005 (0.5%) |

- `buy_stop` = bar_high 56.93 + 0.05 → 56.98 (Wyckoff stop-order entry above the trigger candle).
- `stop` = bar_low 53.13 − 0.10 → 53.03; risk/share 3.95; 2.62 ATR of clearance.
- TP1 = 56.98 + 1.2 × 3.95 = 61.72; TP2 = 56.98 + 2.5 × 3.95 = 66.85 (engine books flat 1.2R / 2.5R).
- `risk_pct` 0.005 — flat, not raised for "strong" setup, sized off the $1,000 sleeve (not the $7,327 desk book).
- `as_of` 2026-12-17 scopes the order ID `TRMB-2026-12-17`.

**Order file written:** `/root/.hermes/profiles/trader/scripts/v5_inject_current.json` (verified: 1 order, TP1/TP2 geometry matches, risk_pct 0.005).
**Watchlist written:** `/root/.hermes/profiles/trader/scripts/watchlist_extra.txt` → TRMB, EQIX, AVGO.

---

## 5. Rejects — single reason each

- **SMCI** — +9.25% on 0.94× volume inside a −55% drawdown: single-bar squeeze, not confirmation. (0/3)
- **POWI** — Spring on 1.04 vol but still below SMA50/EMA200 with stop 1.32 ATR: no confirmation in a downtrend. (0/3)
- **CEG** — Valid SOS candle but stop 0.86 ATR (sub-1 ATR) and 1 share risks $9.41 > $5 cap. (0/3)
- **AMD** — +9.30% on 0.87× volume, below SMA50, $30.86 risk/share — volume divergence plus unaffordable. (0/3)
- **ROG** — Stop 0.53 ATR (too tight) on 0.88× volume into SMA50 resistance. (0/3)
- **MDT** — +0.18% on 0.99 vol below SMA20/SMA50: no impulse; stop 0.92 ATR. (0/3)
- **EQIX** — 1/3 only (Medallion) and $30.07 risk/share — trend intact but unexpressible at 0.5% of a $1,000 sleeve. (1/3, no order)

---

## 6. Falsifiers — what invalidates the live TRMB order

1. **No trigger** — TRMB does not trade through **56.98** within 5 sessions; the order expires unfilled.
2. **Buy-stop fills then reverses** — a close below **53.03** books −1R (−$3.95); stop is structural (below the SOS candle low), not a trailing level.
3. **Volume divergence confirmed** — a second push into the 56.9–57.0 ceiling on volume ratio below 1.0 means the 2.13× bar was a one-off, not initiative; cancel the order rather than re-arm.
4. **Trend failure** — close back below SMA20 (54.05) before the trigger means the "reclaim toward SMA50" thesis is dead.
5. **The 62%-of-range close** — if the next bar opens at its high and closes in the lower half, Medallion's rejection was the right read; stand down.
6. **Sleeve-level** — AVGO remains open; a second concurrent order is capped at 3 total, so TRMB + AVGO = 2 of 3 slots used.

---

*Panel: thorp-edge-evaluation, wyckoff-2-0-trader, medallion-pattern-recognition — 3/3 subagents returned. Levels recomputed independently from the stage-1 CSV before writing the inject file. Sleeve state read-only; no sleeve files touched.*
