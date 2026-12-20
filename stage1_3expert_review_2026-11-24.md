# 2-Stage Monitor → 3-Expert Entry Review — 24 Nov 2026

**Board:** 19 stage-1 signals → 17 unique candidates, built on the **23 Nov 2026** close
(`stage1_signals_2026-11-24.csv`). That session was an index-wide reversal day (S&P 500
+4.73%, VIX 26.62), so every name on this board is **one correlated bet**, not 17 ideas.

**Supersedes the 09:22 pass.** Two mechanical defects in the earlier orders, both found by
reading the sleeve rather than the board:

| Defect | Earlier pass | Sleeve reality (`v5_paper_trader.py`) |
|---|---|---|
| Sizing book | $7,327 desk book, NRG = 5 sh / $34.80 risk | Sleeve `v5_paper_state_x.json` = **$1,000**, `risk_pct` 0.005 → **$5** risk/name |
| TP accounting | TP1 at 2.2–3.4R priced as if the sleeve pays that | Exits are **single-shot** and booked **flat 1.2R at TP1 / 2.5R at TP2** (lines 39–40, 638–645) |

Consequence: a distant structural TP does **not** pay more — it only lowers the chance of
being touched. So TP1/TP2 below are placed at 1.2R / 2.5R, the exact multiples the engine
books. NRG/SITM were de-armed (never filled: NRG 98.16 vs 23 Nov high 98.11) and their
pending slots cleared before the 24 Nov open.

---

## 1. The board

| Ticker | Close | Day % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | From 52w high | Vol× | Bar H / L | MACD h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NATR | 10.53 | +3.4 | 38.9 | 7.0 | 11.12 | 12.07 | 16.74 | −62.6% | 0.67 | 10.65 / 10.30 | +0.02 |
| ARM | 176.67 | +16.1 | 42.0 | 10.4 | 191.92 | 238.37 | 229.00 | −61.0% | 1.25 | 183.58 / 171.20 | +0.20 |
| MRVL | 144.74 | +18.4 | 38.6 | 11.2 | 166.60 | 218.79 | 188.71 | −56.1% | 1.08 | 149.98 / 139.26 | +0.54 |
| AXON | 307.60 | +5.7 | 35.0 | 8.5 | 351.59 | 394.83 | 476.05 | −53.7% | 0.72 | 310.12 / 298.72 | +0.32 |
| LRCX | 209.76 | +14.5 | 42.3 | 9.1 | 221.13 | 265.99 | 264.35 | −52.2% | 1.23 | 217.19 / 204.65 | +0.12 |
| SITM | 438.82 | +21.5 | 47.2 | 11.3 | 436.09 | 529.01 | 519.84 | −51.3% | 1.23 | 442.74 / 406.67 | +1.51 |
| IRTC | 97.74 | +3.2 | 43.7 | 8.7 | 105.84 | 108.93 | 120.15 | −49.2% | 0.82 | 98.93 / 95.76 | +0.23 |
| LKQ | 19.09 | +3.1 | 43.8 | 4.1 | 19.25 | 21.05 | 25.27 | −48.6% | 1.10 | 19.29 / 18.37 | −0.02 |
| NRG | 97.72 | +11.3 | 52.5 | 6.1 | 93.74 | 98.13 | 122.13 | −48.6% | 1.18 | 98.11 / 91.33 | +0.32 |
| MTSI | 231.30 | +18.7 | 48.2 | 10.3 | 229.67 | 262.37 | 262.40 | −44.8% | 1.08 | 232.22 / 219.92 | +0.38 |
| HPE | 48.02 | +17.4 | 44.9 | 8.4 | 49.77 | 57.51 | 45.53 | −34.7% | 2.71 | 51.00 / 45.22 | +0.04 |
| GOOGL | 282.10 | +6.3 | 41.0 | 4.4 | 287.71 | 320.95 | 323.04 | −31.0% | 0.96 | 285.14 / 275.36 | +0.18 |
| GOOG | 279.53 | +5.9 | 40.3 | 4.3 | 285.53 | 317.95 | 321.03 | −30.9% | 1.04 | 282.62 / 273.00 | +0.17 |
| XPEL | 39.17 | +2.8 | 43.7 | 5.6 | 40.28 | 42.78 | 44.36 | −29.9% | 0.93 | 39.71 / 38.52 | +0.12 |
| KEYS | 289.63 | +10.8 | 45.2 | 6.6 | 295.41 | 329.38 | 306.49 | −25.7% | 1.71 | 293.36 / 284.06 | +0.38 |
| ZS | 229.24 | +17.7 | 59.2 | 6.8 | 212.68 | 213.17 | 190.93 | −21.4% | 6.07 | 247.90 / 218.88 | +2.08 |
| HPQ | 28.90 | +3.4 | 45.9 | 4.0 | 29.28 | 30.85 | 27.39 | −20.2% | 1.02 | 29.12 / 28.33 | +0.03 |
| QLYS | 197.69 | +6.3 | 52.0 | 8.3 | 198.06 | 193.64 | 158.37 | −16.1% | 0.72 | 202.00 / 190.60 | +0.78 |
| DXCM | 82.42 | +3.9 | 50.5 | 4.0 | 81.68 | 83.89 | 78.28 | −11.0% | 0.77 | 82.72 / 80.05 | +0.08 |

**Dropped before analysis:** **GOOGL** (same issuer as GOOG) · **ZS** (announced CrowdStrike
all-stock acquisition at 1.135 CRWD/share — closed 229.24, it trades on the deal, not the chart).

**Board-wide facts the experts had to work with:** 13 of 17 closes sit at or below SMA20 ·
16 of 17 below SMA50 · only HPQ (27.39), QLYS (158.37) and DXCM (78.28) are above EMA200 ·
only HPE (2.71×) and KEYS (1.71×) traded real volume · LKQ is the only negative MACD histogram.

---

## 2. Expert verdicts

### Thorp — edge / geometry (score out of 40)

| Ticker | Verdict | Why |
|---|---|---|
| HPQ | **BUY** | 18/40 — only intact long-term trend; 0.84-ATR range, stop 0.80 ATR, 1.79R to SMA50 |
| LKQ | **BUY** | 17/40 — stop 1.35 ATR (outside noise), two real targets; MACD still negative → half size |
| IRTC | no-trade | 2.07R but a 0.39-ATR stop; underperformed the index (+3.2% vs +4.7%) |
| AXON | no-trade | 0.45-ATR stop, 13% vacuum to first resistance |
| NATR / ARM / MRVL / LRCX / SITM / NRG / MTSI / HPE / GOOG / XPEL / KEYS / QLYS / DXCM | no-trade | R:R 0.14R–1.09R; SMA20 or EMA200 sits directly overhead (NRG: entry 98.16 presses SMA50 98.13, the only target above is EMA200 24% away) |

Thorp's summary in his own words: **no name clears 25/40**, and only two clear his 20/40 floor of "paper-tradeable". He scores logical basis, significance and integrity at 1 for all 17 because a single +4.7% index bar provides no independent sample.

### Wyckoff — structure

| Class | Names | Evidence |
|---|---|---|
| Genuine demand | **NRG** (94% close-of-range, 1.18×), **MTSI** (93%, 1.08×), **SITM** (89%, 1.23×) | closed in the upper third, volume ≥1.08×, back at/above SMA20 |
| Dead-cat bounce | ARM (44%), MRVL (51%), LRCX (41%), HPE (48%), KEYS (60%), IRTC (63%), GOOG (68%), AXON (78% on 0.72×) | mid/upper-range closes, no volume expansion |
| No structure | NATR, XPEL, HPQ, QLYS, DXCM | below-average volume, no SOS/SOW bar |

**Orders he wanted:** NRG (stop 98.16 / SL 91.23 / TP 122.13), MTSI (232.27 / 219.82 / 262.37), SITM (442.79 / 406.57 / 519.84).
**Best:** NRG — "closed on its high on 1.18×, first close above SMA20, RSI 52.5 off a −48% drawdown."
**Most deceptive:** HPE — "2.71× volume, the largest in the set, but +17.4% closing at 48% of range: distribution into strength."

### Medallion — signal vs noise

| Question | Finding |
|---|---|
| Day % / RSI / MACD hist | **noise** — day % spans +2.8 to +21.5 (mean +9.8), RSI spans 35.0–52.5 with nothing <30 or >70: no cross-sectional dispersion to rank on |
| Trend alignment | **signal of weakness** — 13/17 below SMA20, 16/17 below SMA50: a bounce inside downtrends, not a breakout |
| Volume | **signal** — only HPE (2.71×) and KEYS (1.71×) >1.5×; five names <0.9× = no participation |
| Base rate | **not derivable** from n=17 on one date; his t>3 test is unanswerable here |

**Ranked:** HPQ, XPEL, LKQ. **BUY:** HPQ (29.17 / 28.23 / 30.30 / 30.85) · XPEL (39.76 / 38.42 / 41.37 / 42.78) · LKQ (19.34 / 18.27 / 20.62 / 21.05). **Independence warning:** "All 17 are long the same reversal beta on one bar, one date — intraday correlation ≈1. Three orders are one bet placed three times."

---

## 3. Consensus (gate = 2 of 3 buy)

| Ticker | Thorp | Wyckoff | Medallion | Verdict |
|---|---|---|---|---|
| **HPQ** | BUY (18/40) | no-trade — no structure | **BUY #1** | ✅ **ORDER** |
| **LKQ** | BUY (17/40) | no-trade — below all MAs | **BUY #3** | ✅ **ORDER** |
| NRG | no-trade | **BUY — best setup** | no-trade | ❌ 1/3 |
| SITM | no-trade | **BUY** | no-trade | ❌ 1/3 |
| MTSI | no-trade | **BUY** | no-trade | ❌ 1/3 |
| XPEL | no-trade | no structure | **BUY #2** | ❌ 1/3 |
| KEYS | no-trade | no-trade | no-trade | ❌ 0/3 |
| all others | no-trade | no-trade | no-trade | ❌ 0/3 |

### Overrides and corrections — stated, per the rules

1. **Medallion's "unsizeable at $5 risk" veto is void.** It rejected NRG, MTSI, SITM, ARM, MRVL, LRCX, HPE, GOOG and KEYS because one share risks more than $5. The sleeve sizes **fractionally to 4 decimals** (`round(..., 4)`, line 496), so a 0.72-share NRG order is perfectly legal. That argument was removed from the evidence, not the names re-admitted — because Thorp's geometry objection stands on its own and Wyckoff alone is 1 vote.
2. **Medallion mis-attributed a volume figure.** It ranked HPQ #1 citing "vol 2.71" — 2.71× is **HPE's** ratio; HPQ is 1.02×. Its own signal section states this correctly, so the ranking survived on trend alignment (only name above EMA200) rather than on volume.
3. **I did not add NRG as a third order.** By far the best-looking bar on the board (94% close, 1.18×) and the only name Wyckoff wanted, but it is 1/3 under the gate — adding it would mean overriding two experts to *add* risk on a correlated book. It is the first name to re-arm if it prints a close above 98.13 (SMA50) on ≥1.2×.
4. **I did not fill to the 3-order cap.** Two passing names, both the same reversal beta, both with one dissenting structural expert — 1.0% total risk is the right size, not 1.5%.
5. **TP geometry changed from the 09:22 pass** (structural 2.2–3.4R → exact 1.2R/2.5R) because the engine books flat R at exit. This is a fix, not a preference: at 3.4R the touch probability collapses while the payoff stays 1.2R.

---

## 4. Orders placed — `v5_inject_current.json` (as_of 2026-11-24)

| # | Ticker | Buy-stop | Stop | Risk/sh | ATR cushion | Shares | Notional | Risk $ | TP1 | TP2 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **HPQ** | 29.17 | 28.23 | 0.94 | 0.80 ATR | 5.3191 | $155.16 | **$5.00** | 30.30 (1.20R) | 31.52 (2.50R) |
| 2 | **LKQ** | 19.34 | 18.27 | 1.07 | 1.35 ATR | 4.6729 | $90.37 | **$5.00** | 20.63 (1.21R) | 22.02 (2.50R) |

**Total:** 2 orders · **$10.00 at risk (1.00% of the $1,000 sleeve)** · $245.53 notional (24.6%) ·
both under the 25% per-name weight cap · order IDs `HPQ-2026-11-24`, `LKQ-2026-11-24` ·
TTL 5 sessions · neither could have filled on the 23 Nov bar (both buy-stops sit above that bar's high).

**Honest expectancy note.** With a 1:1 stop and a flat 1.2R booking, break-even hit rate is
**45.5%**; a driftless random walk gives HPQ 45.4% and LKQ 45.3% to touch TP1 first. These
two orders are therefore **drift bets, not geometry bets** — they need the post-reversal
bounce to continue. That is why the clip stays at 0.5% each and nothing was added.

---

## 5. Rejects — one reason each

- **NRG** — 1/3: entry at 98.16 is the SMA50, and EMA200 (122.13) is the only level above; structural TP unreachable inside the sleeve's flat-1.2R payout.
- **SITM** — 1/3: ATR 11.3% blowoff (+21.5%, RSI 47); one bad day is the entire stop.
- **MTSI** — 1/3: no idea above it isn't also MTSI's own SMA50/EMA200 overlap — single target.
- **XPEL** — 1/3: bounce on 0.93× volume, nothing above SMA20 (40.28) to reach for.
- **KEYS** — 0/3: +10.8% into SMA20 (295.41) on a 1.71× gap; entry would be the resistance.
- **HPE** — 0/3: 2.71× volume but opened at the high (51.00) and closed at 48% of range = supply, not demand.
- **ARM / MRVL / LRCX** — 0/3: +14% to +18% on 1.08–1.25× volume with MAs far overhead; short-covering, no base.
- **AXON** — 0/3: 0.72× volume, RSI 35, −53.7% drawdown, no demand print.
- **GOOG** — 0/3: +5.9% but SMA20 (285.53) caps it 2% up.
- **QLYS / DXCM / HPQ-adjacent laggards (HPQ kept, DXCM/QLYS not)** — 0/3: DXCM sits under SMA50 (83.89) with 0.40R of room; QLYS is above every MA with no reference to target.
- **NATR / IRTC** — 0/3: NATR −62.6% falling knife on 0.67×; IRTC stop would sit 0.39 ATR from entry.
- **GOOGL** — duplicate issuer.
- **ZS** — merger arb against a fixed CRWD exchange ratio, not a chart trade.

---

## 6. Falsifiers

- **HPQ** — a close back under **28.33** (the 23 Nov low) before the buy-stop triggers, or any session that opens above 29.17 and closes below 28.90 (the trigger bar's close) → cancel. After fill: 28.23 is the whole thesis; the 0.80-ATR stop is the tightest on the board and the first thing a normal 1-ATR pullback will take out.
- **LKQ** — a close back under **18.37**, or MACD histogram making a new low while price bounces → cancel. After fill: 18.27.
- **Both** — one bet. If the index gives back Monday's +4.73% and VIX pushes back above 30, cancel both unfilled orders rather than letting them arm into a failing bounce.
- **Whole book** — if the sleeve fills both and they stop out together, that is −$10 (1%) and the correct response is to stand down for the week, not to re-arm the same board.
