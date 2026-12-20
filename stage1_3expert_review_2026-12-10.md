# Stage-1 → 3-Expert Review — 2026-12-10

**Board:** 4 stage-1 signals from the 2-stage monitors (bar date 2026-12-09)
**Sleeve:** $1,000 paper, 0.5% risk/name ($5), max 3 orders
**Result:** 0 of 3 experts vote BUY on any name → **zero orders armed, sleeve stays in cash ($1,023.62)**

---

## 1. Board

| Ticker | Universe | Close | Day % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | DD from 52w | Bar High | Bar Low | Vol Ratio | MACD Hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MARA | Russell 2000 | 5.52 | **+16.46%** | 43.1 | 12.7 | 5.95 | 7.33 | 10.15 | **−66.4%** | 5.59 | 4.83 | 1.50 | +0.02 |
| HUBG | Russell 2000 | 22.27 | **+8.16%** | 42.5 | 6.4 | 23.01 | 25.22 | 34.45 | **−58.2%** | 22.39 | 20.39 | 1.60 | +0.03 |
| KMX | S&P 500 | 50.77 | −0.18% | 46.8 | 3.9 | 51.07 | 52.51 | 52.41 | −22.2% | 51.93 | 50.03 | 1.12 | +0.04 |
| SNPS | S&P 500 | 457.33 | **+8.94%** | 56.9 | 4.9 | 429.25 | 453.76 | 444.09 | −15.2% | 467.27 | 437.24 | **2.36** | **+3.02** |

Computed bar geometry (verified with `level_check_1210.py`):

| Ticker | Buy Stop | Stop | Risk/sh | Risk in ATR | TP1 (1.2R) | TP2 (2.5R) | Close-in-Range | Entry stretch over close | Shares @ $5 |
|---|---|---|---|---|---|---|---|---|---|
| MARA | 5.64 | 4.73 | 0.91 | 1.30× | 6.73 | 7.91 | 0.91 | +2.2% | 5.50 |
| HUBG | 22.44 | 20.29 | 2.15 | 1.52× | 25.02 | 27.82 | 0.94 | +0.8% | 2.33 |
| KMX | 51.98 | 49.93 | 2.05 | 1.04× | 54.44 | 57.10 | **0.39** | +2.4% | 2.44 |
| SNPS | 467.32 | 437.14 | **30.18** | 1.35× | 503.54 | 542.77 | 0.67 | +2.2% | **0.17** |

Breakeven win probability at TP1: `p = 1/(1+R1) = 1/2.2 = 45.5%` for every name.

---

## 2. Expert Verdicts

### Thorp — edge-evaluation

| Ticker | Verdict | Reason |
|---|---|---|
| MARA | NO-TRADE | BTC-beta reflex squeeze 50% off the low; the move *is* the move, no measurable expectation, 12.7% ATR tail |
| HUBG | NO-TRADE | One-off headline bounce inside a freight rate downcycle; nothing beats SPY after costs |
| KMX | NO-TRADE | Not even a signal — +0.18% pin between three clustered MAs, and the worst fill of the batch (+2.4% above close) |
| SNPS | NO-TRADE | Only bullish MA stack, but 30.18/sh risk > $5 budget → 0 shares. Unbuyable at this sleeve size |

Score: nothing here clears the "why is this better than holding SPY" test.

### Wyckoff 2.0

| Ticker | CLV | Structure | Verdict |
|---|---|---|---|
| MARA | 0.91 | Phase B markdown; genuine demand bar but no tested range = no cause. Stop only 1.3 ATR = inside daily noise | NO-TRADE |
| HUBG | 0.94 | Spring-like sweep of 20.39, but 10–35% below all MAs; needs a secondary test before a trigger | NO-TRADE |
| KMX | **0.39** | Upthrust / failed up-move — closes in the lower third. Supply, not demand | NO-TRADE |
| SNPS | 0.67 | **Valid SOS bar** — widest range, 2.36× volume, reclaims SMA20/SMA50/EMA200, MACD hist flips +3.02. Phase C→D | NO-TRADE (mechanics only) |

SNPS is the only textbook setup on the board. It fails on sizing, not on structure — 0.166 shares.

### Medallion — pattern recognition

| Ticker | Close loc | Vol gate (≥1.2, direction-checked) | Verdict |
|---|---|---|---|
| MARA | 90.8% | 1.50 ✓ | NO-TRADE — one leveraged BTC macro bet, n_eff = 1 |
| HUBG | 94.0% | 1.60 ✓ | NO-TRADE — same small-cap risk-on complex, n_eff = 1 |
| KMX | **38.9%** | **1.12 ✗** | NO-TRADE — fails the direction gate outright (high-ish volume down bar) |
| SNPS | 66.9% | 2.36 ✓ | NO-TRADE — one gap bar, no t-stat, 30.18/sh risk = binary trade |

**Effective N of this batch = 2** (one crypto-beta bet + one small-cap-beta bet). Two independent bets, one bar each, cannot produce a t > 3.

---

## 3. Consensus

| Ticker | Thorp | Wyckoff | Medallion | BUY votes | Final |
|---|---|---|---|---|---|
| MARA | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | **NO-TRADE** |
| HUBG | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | **NO-TRADE** |
| KMX | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | **NO-TRADE** |
| SNPS | NO-TRADE | NO-TRADE* | NO-TRADE | 0/3 | **NO-TRADE** |

\* Wyckoff called the SNPS structure a valid SOS but voted NO-TRADE on the sizing arithmetic. All three named it the best chart on the board and all three refused it for the same mechanical reason: 30.18/sh of risk against a $5 per-name budget.

**No overrides applied.** Nothing reached the 2-of-3 threshold, so there was nothing to override.

---

## 4. Orders Placed

**None.** `v5_inject_current.json` written with `"orders": []`, `as_of: 2026-12-10`.

A zero-trade day is the correct output here, not a padded one. The sleeve keeps $1,023.62 in cash and its three closed winners (NUE +2.5R TP2, APH +1.2R TP1, DVN +1.2R TP1) untouched.

---

## 5. Rejects

| Ticker | Single reason dropped |
|---|---|
| MARA | +16.5% reflex spike off a −66% drawdown with no range, no catalyst, and a 1.3-ATR stop sitting inside 12.7% daily noise |
| HUBG | +8.2% one-off bounce 10–35% below every MA — no secondary test, no phase, no cause |
| KMX | Closed at 39% of its bar on a down day with 1.12× volume — the direction gate fails; it is supply, not a signal |
| SNPS | Only valid SOS bar on the board but un-sizeable: 30.18 risk/share vs a $5 budget = 0.17 shares |

---

## 6. Falsifiers (what would invalidate a re-arm)

No live orders, so these are the conditions that would flip a name to BUY:

- **SNPS** — a tight-range secondary test holding 453–457 on declining volume would cut risk/share enough to size 1 share inside the $5 budget. A follow-through gap that fills 467.32 and then rejects back below SMA50 (453.76) falsifies the SOS read entirely.
- **HUBG** — a lighter-volume secondary test of 21.5–22.0 that holds constitutes a real LPS; a break back under 20.39 voids the spring.
- **MARA** — nothing here becomes tradeable without a built range. If it cannot hold 4.83 (bar low) on the next session, the reversal bar is a one-day event and the −66% markdown resumes.
- **KMX** — needs a close above 52.5 (the MA cluster top) on ≥1.5× volume to become a setup at all.

---

*Files written: `v5_inject_current.json`, `watchlist_extra.txt` (intentionally empty — falls back to the monitor's core 18), this review. No sleeve state, trader script or cron job was touched.*
