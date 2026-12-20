# Stage-1 → 3 Experts → V5 Signal Sleeve — 2026-12-15

**Board:** 2 signals from the 2-stage monitors (Russell 2000 only, no S&P 500 names).
**Result:** 0 orders armed. SAH 0/3, GPI 1/3 — neither reached the ≥2-of-3 threshold.
**Sleeve:** carries existing AVGO and UAL (both entered 2026-12-15 from the 12-14 board).
Capital $1,013.38, peak $1,023.62, 2 positions open.

## 1. Board table

| ticker | universe | close | chg % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | DD from 52w | bar high | bar low | vol ratio | MACD hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAH | Russell 2000 | 57.40 | -0.55% | 45.3 | 4.4 | 58.06 | 60.49 | 69.56 | -49.5% | 58.53 | 56.63 | 0.84 | +0.02 |
| GPI | Russell 2000 | 259.80 | +0.52% | 54.4 | 4.1 | 254.50 | 251.21 | 292.88 | -39.4% | 262.44 | 253.49 | 1.01 | +0.30 |

## 2. Expert verdicts

### Thorp (thorp-edge-evaluation) — 0 buys

| ticker | verdict | reason |
|---|---|---|
| SAH | NO-TRADE | No articulated edge; n_eff ≈ 1–1.5 (2 names, 1 day, 1 sector). Stop/ATR = 0.81 — inside one ATR, clips at noise width. R1=1.2 → 45.5% breakeven. Score ~11/40. |
| GPI | NO-TRADE | Same failures; stop/ATR = 0.85, still sub-ATR. Correlated bet, not independent. No benchmark case vs SPY. |

### Wyckoff 2.0 (wyckoff-2-0-trader) — 1 buy

| ticker | verdict | reason |
|---|---|---|
| SAH | NO-TRADE | Markdown below SMA20/50/EMA200; close at 40.5% of range (not upper third); vol 0.84 = shortening of thrust, no SOS bar. |
| GPI | BUY (conditional) | Close 70.8% of range = upper third; reclaimed SMA20/SMA50; vol 1.01 neutral not high → conditional SOS. Levels: buy_stop 262.49 / stop 253.44 / tp1 270.00 (R1 0.83 — poor) / tp2 292.88 (EMA200 magnet). |

### Medallion (medallion-pattern-recognition) — 0 buys

| ticker | verdict | reason |
|---|---|---|
| SAH | NO-TRADE | n_eff ≈ 1–2, t ≈ 0 vs >3.0 bar; RSI 45.3 neutral; same R2K auto/retail complex as GPI → one bet. |
| GPI | NO-TRADE | Same: single-session bar, RSI 54.4 neutral; firing both same day = one bet double-sized. |

## 3. Consensus table

| ticker | Thorp | Wyckoff | Medallion | Votes BUY | Final | Override |
|---|---|---|---|---|---|---|
| SAH | NO | NO | NO | 0/3 | **NO-TRADE** | none |
| GPI | NO | YES (cond.) | NO | 1/3 | **NO-TRADE** | none — 1/3 below ≥2 threshold; Wyckoff's own TP1 R1 0.83 is structurally unprofitable |

## 4. Orders placed

**None.** `v5_inject_current.json` written with `"orders": []` — a zero-trade day is the valid result, not padded.

Level math (for reference only, not armed):
- SAH: buy_stop 58.58 (bar_high 58.53 + 0.05), stop 56.53 → risk/sh 2.05, stop/ATR 0.81, tp1 61.04, tp2 63.70
- GPI: buy_stop 262.49, stop 253.39 → risk/sh 9.10, stop/ATR 0.85, tp1 273.41, tp2 285.24

## 5. Rejects

- **SAH** — 0/3 votes: close in lower-middle of range, vol 0.84 below average, no SOS trigger; stop would sit at 0.81 ATR.
- **GPI** — 1/3 votes (Wyckoff only): volume 1.01 is neutral not high, no SOS confirmation; the one expert who said buy scored its own TP1 at R1 0.83 (breakeven 54.6% win rate — structurally unprofitable), so even that arm does not clear the payoff gate.

## 6. Falsifiers — what invalidates existing sleeve orders

Sleeve carries AVGO (buy_stop 353.27, stop 329.40, tp1 381.91, tp2 412.94) and UAL (buy_stop 113.83, stop 106.87, tp1 122.18, tp2 131.23), both filled 2026-12-15.

- **AVGO** — invalidated if price closes back below the 12-14 breakout candle low (329.50) or fails to hold EMA200 (351.86) on a daily close; the Q4 AI-guide narrative is the only support for the +8.72% gap.
- **UAL** — invalidated if price closes below SMA50 (106.68) or if the sector-wide ~6% WTI drop reverses (airline cohort sell-off was the trigger, not company-specific news).

## 7. Watchlist

`watchlist_extra.txt` = GPI (1 BUY vote, per rule), AVGO, UAL (open sleeve positions). SAH has 0 votes and is not watched.
