# Stage-1 → 3 Experts → V5 Signal Sleeve — 2026-11-30

**Board:** 63 stage-1 signals, bar date 2026-11-27 (last completed session). Board widened from 24 signals on 27 Nov.
**Sleeve:** $1,000 paper, 0.5% risk per name ($5), max 3 orders. Engine: `v5_sleeve_cron.sh` (job 6282d2f46c82) — this file is only the board of record.
**Result:** **1 order armed (EAT)**. 62 rejects, 56 of them with zero votes across all three experts.

Board shape: 55/63 below the 50-day, 49/63 below both the 50-day and 200-day, 0/63 with volume ≥ 1.0x (max 0.86, median 0.44), median drawdown -27.4%. This is a bounce inside a broad markdown, not a fresh uptrend.

## 1. Stage-1 board

| # | Ticker | Universe | Close | Day % | RSI14 | ATR% | DD from 52w | Vol ratio | Votes T/W/M |
|---|--------|----------|-------|-------|-------|------|-------------|-----------|-------------|
| 1 | TTMI | Russell 2000 | 63.16 | +8.58% | 40.9 | 12.6% | -71.8% | 0.62 | 0/0/0 |
| 2 | ARM | NASDAQ 100 | 171.55 | +6.22% | 42.2 | 10.3% | -62.1% | 0.44 | 0/0/0 |
| 3 | GLW | S&P 500 | 105.08 | +4.83% | 42.3 | 8.6% | -61.3% | 0.44 | 0/0/0 |
| 4 | APTV | S&P 500 | 38.09 | +1.44% | 41.8 | 3.7% | -57.2% | 0.53 | 0/0/0 |
| 5 | HUBG | Russell 2000 | 22.93 | -1.50% | 32.9 | 4.1% | -56.9% | 0.45 | 0/0/0 |
| 6 | EVCM | Russell 2000 | 6.48 | +8.91% | 41.4 | 12.1% | -55.0% | 0.67 | 0/0/0 |
| 7 | LITE | Russell 2000 | 514.63 | +7.98% | 39.3 | 12.2% | -55.0% | 0.42 | 0/0/0 |
| 8 | SITM | Russell 2000 | 413.31 | +7.04% | 45.6 | 11.2% | -54.2% | 0.39 | 0/0/0 |
| 9 | SMCI | Russell 2000 | 23.76 | +1.93% | 38.1 | 10.3% | -53.8% | 0.44 | 0/0/0 |
| 10 | POWI | Russell 2000 | 43.23 | +4.42% | 48.0 | 7.5% | -52.6% | 0.49 | 0/0/0 |
| 11 | BL | Russell 2000 | 28.87 | +1.58% | 51.0 | 5.4% | -51.5% | 0.46 | 0/0/0 |
| 12 | PRAA | Russell 2000 | 10.95 | +2.43% | 29.3 | 8.7% | -51.4% | 0.44 | 0/0/0 |
| 13 | KALU | Russell 2000 | 97.78 | +3.37% | 37.5 | 5.5% | -51.1% | 0.22 | 0/0/0 |
| 14 | SANM | Russell 2000 | 145.23 | +4.81% | 43.2 | 9.7% | -49.7% | 0.22 | 0/0/0 |
| 15 | SAH | Russell 2000 | 59.97 | +2.34% | 47.0 | 4.2% | -47.2% | 0.31 | 0/0/0 |
| 16 | ACLS | Russell 2000 | 103.00 | +6.26% | 49.1 | 7.6% | -46.8% | 0.58 | 0/0/0 |
| 17 | MYRG | Russell 2000 | 271.41 | +3.94% | 49.7 | 5.4% | -46.1% | 0.27 | 0/0/0 |
| 18 | NFLX | S&P 500 | 60.93 | +2.56% | 44.6 | 3.1% | -44.5% | 0.55 | 0/0/0 |
| 19 | CMI | S&P 500 | 431.16 | +2.48% | 39.1 | 3.8% | -41.6% | 0.30 | 0/0/0 |
| 20 | AROC | Russell 2000 | 27.06 | +0.67% | 45.2 | 4.5% | -35.9% | 0.43 | 0/0/0 |
| 21 | BDC | Russell 2000 | 103.16 | +3.98% | 50.5 | 5.2% | -35.5% | 0.28 | 0/0/0 |
| 22 | TBBK | Russell 2000 | 47.18 | +1.64% | 47.6 | 3.2% | -35.4% | 0.33 | 0/0/0 |
| 23 | BKR | S&P 500 | 47.47 | +2.39% | 41.9 | 3.6% | -32.6% | 0.31 | 0/0/0 |
| 24 | MDB | NASDAQ 100 | 320.12 | +2.10% | 46.8 | 6.2% | -32.3% | 0.52 | 0/0/0 |
| 25 | IIIN | Russell 2000 | 26.25 | -1.69% | 39.6 | 3.4% | -31.7% | 0.86 | 0/0/0 |
| 26 | PTCT | Russell 2000 | 62.13 | +0.13% | 49.6 | 3.7% | -31.6% | 0.40 | 0/0/0 |
| 27 | QCOM | S&P 500 | 179.27 | +6.29% | 56.3 | 5.7% | -31.0% | 0.62 | 0/1/0 |
| 28 | MMI | Russell 2000 | 23.92 | +0.34% | 36.7 | 4.1% | -28.7% | 0.71 | 0/0/0 |
| 29 | KEYS | S&P 500 | 278.74 | +4.13% | 43.4 | 6.3% | -28.5% | 0.44 | 0/0/0 |
| 30 | NTAP | S&P 500 | 172.67 | +4.65% | 43.6 | 6.1% | -28.3% | 0.45 | 0/0/0 |
| 31 | GMED | Russell 2000 | 72.85 | +0.93% | 47.9 | 3.7% | -28.2% | 0.22 | 0/0/0 |
| 32 | ARE | S&P 500 | 43.37 | +0.65% | 50.1 | 3.5% | -27.4% | 0.24 | 0/0/0 |
| 33 | GRBK | Russell 2000 | 60.45 | +0.12% | 47.1 | 3.5% | -27.3% | 0.53 | 0/0/0 |
| 34 | CTSH | S&P 500 | 63.42 | +0.16% | 52.9 | 3.7% | -27.1% | 0.63 | 1/0/0 |
| 35 | RBC | Russell 2000 | 489.13 | +2.51% | 52.6 | 3.0% | -26.7% | 0.59 | 0/0/0 |
| 36 | NVR | S&P 500 | 6,034.41 | +0.29% | 54.4 | 3.4% | -26.4% | 0.33 | 0/0/0 |
| 37 | KELYA | Russell 2000 | 13.22 | +0.30% | 36.1 | 3.8% | -25.5% | 0.58 | 0/0/0 |
| 38 | ATI | Russell 2000 | 181.40 | +3.46% | 52.1 | 6.4% | -25.5% | 0.42 | 0/0/0 |
| 39 | IBM | S&P 500 | 248.08 | +1.89% | 57.5 | 2.8% | -25.4% | 0.70 | 0/1/0 |
| 40 | FCFS | Russell 2000 | 179.47 | +1.60% | 45.7 | 3.4% | -24.9% | 0.43 | 0/0/0 |
| 41 | BAC | S&P 500 | 49.07 | +1.09% | 43.0 | 2.3% | -24.8% | 0.54 | 0/0/0 |
| 42 | EQT | S&P 500 | 51.86 | +0.64% | 51.1 | 3.0% | -24.0% | 0.43 | 0/0/0 |
| 43 | ADM | S&P 500 | 67.82 | +1.74% | 37.7 | 2.9% | -23.6% | 0.31 | 0/0/0 |
| 44 | GEF | Russell 2000 | 70.54 | +3.34% | 42.5 | 3.6% | -22.1% | 0.47 | 0/0/1 |
| 45 | RELY | Russell 2000 | 21.84 | +0.74% | 46.5 | 4.9% | -22.0% | 0.48 | 0/0/0 |
| 46 | ROK | S&P 500 | 394.25 | +2.43% | 46.6 | 3.8% | -20.7% | 0.45 | 0/0/0 |
| 47 | NOV | Russell 2000 | 17.47 | +2.46% | 47.0 | 3.3% | -20.3% | 0.34 | 0/0/0 |
| 48 | KMX | S&P 500 | 52.43 | +1.43% | 49.6 | 4.2% | -19.7% | 0.32 | 0/0/0 |
| 49 | META | S&P 500 | 628.96 | +3.13% | 50.3 | 3.9% | -19.3% | 0.64 | 0/0/0 |
| 50 | VNOM | Russell 2000 | 41.71 | +1.71% | 49.8 | 2.7% | -18.4% | 0.41 | 0/0/0 |
| 51 | NWS | S&P 500 | 29.25 | +1.07% | 43.6 | 2.7% | -18.2% | 0.35 | 0/0/0 |
| 52 | ICFI | Russell 2000 | 82.90 | +1.02% | 47.1 | 3.7% | -17.6% | 0.53 | 0/0/1 |
| 53 | EAT | Russell 2000 | 210.24 | +3.00% | 56.6 | 4.3% | -17.5% | 0.49 | 1/1/0 |
| 54 | PLD | S&P 500 | 126.95 | -0.06% | 48.2 | 1.9% | -17.2% | 0.35 | 0/0/0 |
| 55 | NWSA | S&P 500 | 26.30 | +0.84% | 42.0 | 2.5% | -16.9% | 0.28 | 0/0/0 |
| 56 | WMB | S&P 500 | 67.13 | +1.02% | 46.0 | 2.9% | -16.2% | 0.33 | 0/0/0 |
| 57 | SPSC | Russell 2000 | 81.76 | +0.85% | 49.7 | 3.0% | -15.3% | 0.17 | 0/0/0 |
| 58 | JCI | S&P 500 | 137.16 | +0.48% | 45.3 | 3.8% | -14.5% | 0.57 | 0/0/0 |
| 59 | TEL | S&P 500 | 217.82 | +3.00% | 53.9 | 3.9% | -13.8% | 0.63 | 0/0/0 |
| 60 | WOR | Russell 2000 | 59.09 | +1.84% | 47.9 | 3.7% | -12.5% | 0.27 | 0/0/0 |
| 61 | GRMN | S&P 500 | 287.46 | +2.76% | 54.5 | 3.1% | -8.5% | 0.32 | 0/0/0 |
| 62 | MMSI | Russell 2000 | 86.91 | -0.02% | 49.1 | 2.6% | -8.4% | 0.29 | 1/0/0 |
| 63 | NDSN | S&P 500 | 324.17 | +0.98% | 51.8 | 2.6% | -4.4% | 0.44 | 0/0/0 |

## 2. Expert verdicts

### 2.1 Thorp — edge evaluation

| Ticker | Buy-stop | Stop | TP1 | TP2 | Why |
|--------|----------|------|-----|-----|-----|
| EAT | 211.29 | 202.50 | 221.84 | 233.26 | 200d intact; 20d reclaim, 0.97 ATR stop clears noise |
| CTSH | 64.59 | 62.78 | 66.76 | 69.12 | full MA stack; inside-day coil above 20d, no chase |
| MMSI | 87.93 | 84.89 | 91.58 | 95.53 | tight base above 200d; widest stop still 1.35 ATR |

No-trade (60): ACLS, ADM, APTV, ARE, ARM, AROC, ATI, BAC, BDC, BKR, BL, CMI, EQT, EVCM, FCFS, GEF, GLW, GMED, GRBK, GRMN, HUBG, IBM, ICFI, IIIN, JCI, KALU, KELYA, KEYS, KMX, LITE, MDB, META, MMI, MYRG, NDSN, NFLX, NOV, NTAP, NVR, NWS, NWSA, PLD, POWI, PRAA, PTCT, QCOM, RBC, RELY, ROK, SAH, SANM, SITM, SMCI, SPSC, TBBK, TEL, TTMI, VNOM, WMB, WOR

Year-end forced-seller exhaustion in names that never lost the 200d; the other side is tax-loss and mandate selling. 47/63 mechanical stops sit inside 0.75 ATR, so board-wide expectancy is negative; only 3 names cleared the 0.40 WR / +0.10R net expectancy filter. NDSN cleared the gates but failed the benchmark test (beta, +5% TP2). $15 total risk.

### 2.2 Wyckoff 2.0 — structure, volume, order flow

| Ticker | Buy-stop | Stop | TP1 | TP2 | Why |
|--------|----------|------|-----|-----|-----|
| QCOM | 180.45 | 170.27 | 192.67 | 205.90 | gap-and-go across 20/50/200d, close 89% of range, widest bar on the board |
| IBM | 248.99 | 244.17 | 254.77 | 261.04 | BUEC test of the 200d after breakout on best up-bar volume (0.70), holds 20/50d |
| EAT | 211.29 | 202.50 | 221.84 | 233.27 | wide-range demand bar, close 88% of range, above all MAs, MACD +1.05 |

No-trade (60): ACLS, ADM, APTV, ARE, ARM, AROC, ATI, BAC, BDC, BKR, BL, CMI, CTSH, EQT, EVCM, FCFS, GEF, GLW, GMED, GRBK, GRMN, HUBG, ICFI, IIIN, JCI, KALU, KELYA, KEYS, KMX, LITE, MDB, META, MMI, MMSI, MYRG, NDSN, NFLX, NOV, NTAP, NVR, NWS, NWSA, PLD, POWI, PRAA, PTCT, RBC, RELY, ROK, SAH, SANM, SITM, SMCI, SPSC, TBBK, TEL, TTMI, VNOM, WMB, WOR

Board is markdown, not accumulation: 55 of 63 sit below the 50-day and no name printed SOS volume (max 0.86, IIIN on a down bar). The three buys are trend-repair only and low-volume, so the buy-stops demand follow-through. Poor trigger candles: META opened high and closed mid-range; APTV, BL, PRAA, BAC, EQT, CTSH, JCI, MMI, NDSN closed in the lower half; IIIN was a down bar on the heaviest volume. No volume-at-price data, so targets are R-multiples, not HVN/VPOC. Alternative: a QCOM rejection at 180.45 that loses 170.27 makes the bar an upthrust.

### 2.3 Medallion — pattern recognition

| Ticker | Buy-stop | Stop | TP1 | TP2 | Why |
|--------|----------|------|-----|-----|-----|
| GEF | 70.77 | 68.32 | 73.71 | 76.89 | 4/4 independent axes, close 92% of range, MACD +38bp |
| ICFI | 83.64 | 81.32 | 86.42 | 89.44 | sits on the 200d, MACD +45bp, volume above board median |

No-trade (61): ACLS, ADM, APTV, ARE, ARM, AROC, ATI, BAC, BDC, BKR, BL, CMI, CTSH, EAT, EQT, EVCM, FCFS, GLW, GMED, GRBK, GRMN, HUBG, IBM, IIIN, JCI, KALU, KELYA, KEYS, KMX, LITE, MDB, META, MMI, MMSI, MYRG, NDSN, NFLX, NOV, NTAP, NVR, NWS, NWSA, PLD, POWI, PRAA, PTCT, QCOM, RBC, RELY, ROK, SAH, SANM, SITM, SMCI, SPSC, TBBK, TEL, TTMI, VNOM, WMB, WOR

Single cross-section, no time series, no t-stat: every read is a weak prior. Correlation check cut apparent confirmations by two-thirds — RSI and ATR-stretch correlate 0.96, trend-vs-EMA200 -0.71, so 'six signals' is really three independent axes. No name has volume >= 1.0x (max 0.86 IIIN, median 0.44): the bounce lacks participation and a broad green day is beta, not alpha. Took 2 of 3 slots rather than pad. With n=63 and no out-of-sample test, treat the ranking as a prior to monitor, not a validated edge.

## 3. Consensus (gate: ≥2 of 3)

| Ticker | Thorp | Wyckoff | Medallion | Final | Note |
|--------|-------|---------|-----------|-------|------|
| EAT | BUY | BUY | no-trade | **ORDER** | only 2/3; demand bar closing 88% of range above all MAs — caveat 0.49x volume |
| QCOM | no-trade | BUY | no-trade | reject | Thorp: gap-up fails cost/benchmark — fails at 1/3 |
| CTSH | BUY | no-trade | no-trade | reject | Wyckoff: lower-half close, no SOS — fails at 1/3 |
| IBM | no-trade | BUY | no-trade | reject | no second vote |
| GEF | no-trade | no-trade | BUY | reject | no second vote |
| ICFI | no-trade | no-trade | BUY | reject | no second vote |
| MMSI | BUY | no-trade | no-trade | reject | thin 0.29x volume; no second vote |

All other 56 names were 0/3 and are not listed above.

**Overrides:** none. EAT was the only name where an override was considered — both voters flagged sub-0.5x volume (0.49x). It stays because the sleeve enters on a buy-stop above 211.29: a fill itself proves the follow-through the experts demanded, and a non-fill expires the order without risk.

**Correction to one expert rationale:** Medallion argued the $5 risk budget blocks 20 of 63 names. It does not — the sleeve sizes by risk (`shares = $5 / risk_per_share`), so a wide stop shrinks the position instead of blocking it. Verified across the board: the largest notional any name would need at $5 risk is $591 (PLD — a 1.9% ATR stock), still under the $1,000 sleeve. The two Medallion picks still fail on votes (1/3), so the outcome is unchanged.

## 4. Orders placed

| Ticker | Buy-stop | Stop | TP1 | TP2 | Risk | Shares | Notional |
|--------|----------|------|-----|-----|------|--------|----------|
| EAT | 211.29 | 202.50 | 221.84 | 233.27 | $5.00 | 0.5688 | $120.19 |

EAT: buy-stop = bar high 211.24 + 0.05; stop = bar low 202.60 − 0.10; risk/share $8.79; TP1 = +1.2R, TP2 = +2.5R. Order expires after 5 sessions if unfilled.

## 5. Rejects

| Ticker | Votes T/W/M | Single reason dropped |
|--------|-------------|-----------------------|
| TTMI | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| ARM | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| GLW | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| APTV | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| HUBG | 0/0/0 | 0/3 — closed at 20% of range, supply into the close |
| EVCM | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| LITE | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| SITM | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| SMCI | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| POWI | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| BL | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| PRAA | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| KALU | 0/0/0 | 0/3 — dead volume 0.22x, no participation |
| SANM | 0/0/0 | 0/3 — dead volume 0.22x, no participation |
| SAH | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| ACLS | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| MYRG | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| NFLX | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| CMI | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| AROC | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| BDC | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| TBBK | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| BKR | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| MDB | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| IIIN | 0/0/0 | 0/3 — down bar (-1.7%) on the board's heaviest volume (0.86x) — distribution, not demand |
| PTCT | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| QCOM | 0/1/0 | 1/3 (Wyckoff only) — Thorp: +6.3% gap-up fails the cost/benchmark test; Medallion no-trade |
| MMI | 0/0/0 | 0/3 — closed at 16% of range, supply into the close |
| KEYS | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| NTAP | 0/0/0 | 0/3 — below the 50d, downtrend intact |
| GMED | 0/0/0 | 0/3 — dead volume 0.22x, no participation |
| ARE | 0/0/0 | 0/3 — dead volume 0.24x, no participation |
| GRBK | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| CTSH | 1/0/0 | 1/3 (Thorp only) — Wyckoff: close at 33% of range, no SOS volume; Medallion no-trade |
| RBC | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| NVR | 0/0/0 | 0/3 — no volume confirmation (0.33x) |
| KELYA | 0/0/0 | 0/3 — closed at 24% of range, supply into the close |
| ATI | 0/0/0 | 0/3 — MACD hist +0.00, momentum not turned |
| IBM | 0/1/0 | 1/3 (Wyckoff only) — Thorp and Medallion no-trade; no second confirmation |
| FCFS | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| BAC | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| EQT | 0/0/0 | 0/3 — closed at 29% of range, supply into the close |
| ADM | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| GEF | 0/0/1 | 1/3 (Medallion only) — still 5.8% below the 200d; no Wyckoff structure |
| RELY | 0/0/0 | 0/3 — below the 50d, downtrend intact |
| ROK | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| NOV | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| KMX | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| META | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| VNOM | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| NWS | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| ICFI | 0/0/1 | 1/3 (Medallion only) — no SOS volume bar; Thorp no-trade |
| PLD | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| NWSA | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| WMB | 0/0/0 | 0/3 — below the 50d and 200d, no trend repair |
| SPSC | 0/0/0 | 0/3 — dead volume 0.17x, no participation |
| JCI | 0/0/0 | 0/3 — closed at 18% of range, supply into the close |
| TEL | 0/0/0 | 0/3 — MACD hist -0.09, momentum not turned |
| WOR | 0/0/0 | 0/3 — below the 50d, downtrend intact |
| GRMN | 0/0/0 | 0/3 — no volume confirmation (0.32x) |
| MMSI | 1/0/0 | 1/3 (Thorp only) — 0.29x volume, no SOS bar for the other two |
| NDSN | 0/0/0 | 0/3 — -4.4% off the high but below the 50d, no trigger |

For 0/3 names the vote is the operative reason; the table shows the data defect that kept every expert out. For 1/3 names the missing votes are the reason.

## 6. Falsifiers

**EAT order**
- No trade through 211.29 within 5 sessions → order expires unfilled; no position, no loss.
- Fill, then a close below 202.50 → stop out at −$5 (0.5% of sleeve).
- A close back below SMA20 201.79 before the trigger → the trend-repair read is dead; do not re-arm on the same bar.
- A breakout that prints volume < 0.5x → the demand read failed even though price cleared; treat any fill as suspect and keep the stop mechanical.

**Board level**
- The 63-name board is one correlated factor (broad tech/industrial de-rating), not 63 independent bets. If the index resumes lower, every "trend repair" read fails together — this is why only the single 2-of-3 name is armed.
