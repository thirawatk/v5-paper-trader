# Stage-1 → 3 Expert → V5 Signal Sleeve — 2026-12-16

Board: `stage1_signals_2026-12-16.csv` · 6 signals · sleeve $1,000 · max 3 orders · 0.5% risk/name
Result: **0 orders armed** — no name reached ≥2/3 buy votes. Sleeve carries open AVGO and UAL.

## 1. Stage-1 board (2026-12-15 bars)

| Ticker | Universe | Close | Day % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | DD% | Bar High | Bar Low | Vol Ratio | MACD hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | S&P 500 | 108.32 | +9.86 | 49.5 | 5.7 | 104.96 | 119.79 | 146.77 | -56.7 | 110.29 | 101.58 | 2.66 | 0.90 |
| TWLO | Russell 2000 | 176.66 | +4.30 | 39.6 | 4.7 | 182.74 | 218.89 | 200.18 | -42.7 | 177.43 | 169.70 | 0.98 | 0.04 |
| NTRA | Russell 2000 | 297.44 | +2.69 | 43.2 | 4.7 | 299.14 | 347.74 | 295.24 | -32.0 | 298.57 | 288.37 | 0.91 | 0.56 |
| UHS | S&P 500 | 180.99 | +1.66 | 49.2 | 3.2 | 181.02 | 183.57 | 179.13 | -25.8 | 185.02 | 176.84 | 1.34 | 0.10 |
| URBN | Russell 2000 | 70.95 | -0.76 | 36.8 | 4.5 | 75.96 | 82.27 | 76.21 | -24.2 | 72.02 | 70.21 | 0.76 | 0.15 |
| WST | S&P 500 | 367.68 | +0.61 | 41.8 | 3.2 | 376.43 | 387.13 | 344.27 | -16.1 | 372.28 | 362.12 | 0.73 | 0.29 |

Filter check: no GOOGL/GOOG pair. ORCL +9.86% checked for M&A — it was a fiscal-Q2 earnings beat
(revenue $22.1B, OCI +146%, raised guidance, FCF -$24.4B), so it stays as a chart trade. All 6 kept.

## 2. Expert verdicts

### Thorp edge evaluation — recommends ORCL only

| Ticker | Verdict | Reason |
|---|---|---|
| ORCL | **BUY** | Earnings repricing on 2.66x volume from RSI 49.5; sellers = capitulation shorts into the FCF overhang. Counter-trend (below SMA50/EMA200) so 0.5% size only. |
| TWLO | NO-TRADE | Below SMA20/50/200, MACD ~0, vol 0.98 — no mispricing story. |
| NTRA | NO-TRADE | Chop between SMA20/EMA200, no catalyst; 1.2R breakeven (45.5%) not plausible. |
| UHS | NO-TRADE | Sits on SMA20, no confirmed turn, stop width noise-width for the tape. |
| URBN | NO-TRADE | Below all MAs, down bar, vol 0.76 — short-side risk only. |
| WST | NO-TRADE | Above EMA200 only, vol 0.73, no catalyst — no 2-sentence edge. |

### Wyckoff 2.0 — recommends none

| Ticker | Verdict | Reason |
|---|---|---|
| ORCL | NO-TRADE | Close location 77.4% (fails upper third at 0.77 vs 0.67 gate read), earnings gap with -$24.4B FCF = news spike, not SOS; below SMA50/EMA200. |
| TWLO | NO-TRADE | Vol 0.98 fails gate; bounce inside downtrend, no SOS. |
| NTRA | NO-TRADE | Close location 88.9% but vol 0.91 < 1.0 fails gate; still under SMA20/SMA50. |
| UHS | NO-TRADE | Closed mid-range (50.7%), off the high on 1.34x volume = intraday supply/upthrust, not SOS. |
| URBN | NO-TRADE | Bearish close, vol 0.76, below all MAs — SOW continuation, no spring. |
| WST | NO-TRADE | Vol 0.73, below SMA20/SMA50, no breakout. |

### Medallion pattern recognition — recommends none

| Ticker | Verdict | Reason |
|---|---|---|
| ORCL | NO-TRADE | n_eff = 1, t-stat unreachable; earnings-gap bar is a news gap, not a validated pattern; -56.7% DD counter-trend bounce. |
| TWLO | NO-TRADE | Vol 0.98 fails gate; no impulse (MACD 0.04), below all MAs. |
| NTRA | NO-TRADE | Vol 0.91 fails gate; no volume-backed demand. |
| UHS | NO-TRADE | Vol 1.34 clears gate but close is 50.7% of range — direction-blind artifact, no edge. |
| URBN | NO-TRADE | Down bar, vol 0.76, below all MAs. |
| WST | NO-TRADE | Vol 0.73, no volume confirmation, no breakout. |

Effective bet count: all 6 are the same deep-drawdown bounce complex (DD -16% to -57%);
two firing same day would be one bet double-sized. Multiple-testing on n=1 bar/name justifies
zero confidence above noise.

## 3. Consensus

| Ticker | Thorp | Wyckoff | Medallion | Votes BUY | Final |
|---|---|---|---|---|---|
| ORCL | BUY | NO-TRADE | NO-TRADE | 1/3 | **NO-TRADE** (below 2/3 threshold) |
| TWLO | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | NO-TRADE |
| NTRA | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | NO-TRADE |
| UHS | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | NO-TRADE |
| URBN | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | NO-TRADE |
| WST | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | NO-TRADE |

No overrides. ORCL's single buy vote does not clear the ≥2-of-3 rule; the two dissents are
structural (close location 77.4% not upper-third; volume gate direction-blind on an earnings gap).

## 4. Orders placed

None. `v5_inject_current.json` written with `orders: []` (as_of 2026-12-16).

Reference geometry — what ORCL would have been if armed, so the miss is measurable later:
buy_stop 110.34 (bar_high + 0.05) · stop 101.48 (bar_low - 0.10) · R = 8.86 · R/ATR = 1.43 ·
TP1 120.97 (1.2R) · TP2 132.49 (2.5R) · risk_per_share 8.86 > $5 sleeve cap → 1 share max,
capped risk $5 (0.5%). Pure stop is 1.43 ATR wide — the only name with a stop wider than noise.

## 5. Rejects — one line each

- **ORCL** — 1/3 only; earnings-gap bar, close at 77% of range, below SMA50/EMA200.
- **TWLO** — vol 0.98 fails gate; below all three MAs, MACD ~0.
- **NTRA** — vol 0.91 fails gate; still under SMA20/SMA50.
- **UHS** — closed mid-range (50.7%) on 1.34x = supply/upthrust, not SOS.
- **URBN** — down bar, vol 0.76, below all MAs — SOW continuation.
- **WST** — vol 0.73, below SMA20/SMA50, no breakout.

## 6. Falsifiers (for the next board)

- **ORCL re-arm watch:** a close above 110.34 on ≥1.5x volume with close location ≥80% would
  flip the Wyckoff/Medallion reads; alternatively a reclaim of SMA50 119.79 changes the trend
  context from counter-trend to continuation. Until then it stays 1/3.
- **Any name re-fire:** needs vol_ratio ≥1.0 AND close-location ≥67% (upper third) AND price
  above SMA20 for a long trigger. None met all three.
- **Sleeve open positions** (AVGO, UAL) unchanged — not re-underwritten by this board.
