# Stage-1 → 3 Experts → V5 Signal Sleeve — 2026-11-25

**Result: ZERO ORDERS.** 9 stage-1 signals, 0 cleared the 2-of-3 expert gate.
Sleeve state: no positions, $1,000, nothing armed. Zero-trade day, not padded.

---

## 1. Board (9 signals, 24 Nov 2026 close)

| ticker | universe | close | day % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | dd from 52w | bar_high | bar_low | vol_ratio | MACD hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SYM | Russell 2000 | 37.39 | +6.92 | 52.3 | 7.4 | 35.95 | 39.42 | 44.32 | −57.5% | 38.42 | 33.54 | 2.20 | 0.15 |
| ARWR | Russell 2000 | 48.33 | +9.74 | 42.1 | 7.6 | 51.36 | 58.06 | 64.84 | −49.4% | 49.26 | 43.88 | 1.36 | 0.05 |
| MELI | NASDAQ 100 | 1450.31 | +1.77 | 38.6 | 4.6 | 1524.32 | 1692.68 | 1801.77 | −38.1% | 1451.18 | 1405.87 | 0.78 | 0.21 |
| ILMN | S&P 500 | 204.52 | −0.37 | 40.3 | 5.9 | 220.32 | 247.85 | 194.32 | −33.9% | 208.38 | 199.31 | 0.69 | 0.39 |
| CYTK | Russell 2000 | 59.90 | +11.36 | 54.8 | 5.6 | 56.95 | 61.33 | 66.18 | −32.2% | 59.97 | 54.10 | 1.35 | 0.38 |
| MDGL | Russell 2000 | 429.80 | +7.75 | 50.9 | 4.9 | 416.01 | 457.64 | 480.76 | −30.1% | 434.50 | 399.04 | 0.95 | 0.95 |
| UNF | Russell 2000 | 233.19 | +0.79 | 41.3 | 3.8 | 241.01 | 253.17 | 252.17 | −24.0% | 236.29 | 229.70 | 0.57 | 0.04 |
| INVA | Russell 2000 | 19.27 | +2.23 | 45.5 | 3.7 | 19.51 | 20.37 | 20.98 | −23.4% | 19.30 | 18.81 | 0.99 | 0.05 |
| GH | Russell 2000 | 158.00 | +2.48 | 50.0 | 6.4 | 158.84 | 166.47 | 139.51 | −17.3% | 159.81 | 149.79 | 0.90 | 0.54 |

**Board-wide read (the decisive fact):** 6 of 9 are biotech (ARWR, ILMN, CYTK, MDGL, INVA, GH). All the up-days fired in the same session on the same catalyst — biotech peers rallied after **Sanofi agreed to acquire Insmed for $41B** (reported 24 Nov), with CYTK explicitly noted as up **without company-specific news** while the S&P fell 1.2%. This is one correlated sector-beta move, not nine independent setups. Effective sample size ≈ 1–2, not 9.

Filter pass: no GOOGL/GOOG duplicate; no name >25% (so no M&A-target exclusion triggered by rule, though the *cause* of the move is M&A sympathy). ILMN at −0.37% is not even an up-day — the stage-1 filter is internally inconsistent.

---

## 2. Expert verdicts

### Thorp edge evaluation (0 buys)
| ticker | verdict | reason |
|---|---|---|
| SYM | NO-TRADE | 0.99 sh at $5 risk; 13.1% stop, TP1 lands on EMA200 supply |
| ARWR | NO-TRADE | 0.90 sh <1; MACD flat 0.05, +9.7% bar already spent |
| MELI | NO-TRADE | 0.11 sh; $45/unit risk, volume 0.78 = no demand |
| ILMN | NO-TRADE | 0.54 sh; down day, below all MAs, no edge |
| CYTK | NO-TRADE | 0.83 sh; 10% stop, TP1 must chew SMA50/EMA200 |
| MDGL | NO-TRADE | 0.14 sh; best momentum on board but unownable at $5 |
| UNF | NO-TRADE | 0.74 sh; volume dry 0.57, MACD 0.04, no trigger |
| INVA | NO-TRADE | size-viable (7 sh) but vol 0.99, MACD 0.05, TP2 off EMA200 |
| GH | NO-TRADE | 0.49 sh; 6.4% stop, no volume confirmation |

Thorp's cut: no definable edge + the sleeve's own history (189 WF trades, +0.113R, 2.5R hit 1%, alpha −29.5%/yr) says single-up-day bounces in downtrends are not tradeable at 2.5R targets.

### Wyckoff 2.0 (1 buy — GH)
| ticker | verdict | phase / structure |
|---|---|---|
| SYM | NO-TRADE | Phase A automatic rally only; −57% markdown, no range, 2.2× unconfirmed |
| ARWR | NO-TRADE | markdown bounce noise; below SMA20/50/EMA200, no range, no spring |
| MELI | NO-TRADE | no demand (0.78), trend-continuation down under all MAs |
| ILMN | NO-TRADE | EMA200 "reclaim" on 0.69 vol = no demand; below SMA20/50 |
| CYTK | NO-TRADE | Phase A stopping action; close at high but no prior range to spring from |
| MDGL | NO-TRADE | up bar on 0.95 = no effort; still under SMA50/EMA200 |
| UNF | NO-TRADE | 0.57 volume, no demand; markdown under all MAs |
| INVA | NO-TRADE | 0.99 volume, no demand; drift below all MAs |
| **GH** | **BUY** | **Phase 4 reaccumulation: shakeout to 149.79, no-supply close near high, above EMA200** |

GH levels per Wyckoff: buy_stop 159.86 · stop 149.69 · risk $10.17 · TP1 172.06 · TP2 185.29. Overhead supply: SMA50 166.47 sits *below* TP1 — expect a fight there.

### Medallion pattern recognition (0 buys)
| ticker | verdict | statistical reason |
|---|---|---|
| SYM | NO-TRADE | −57.5% dd, MACDh 0.15 thinnest, faded 2.7% off high |
| ARWR | NO-TRADE | below all MAs, 11.2% stop, one share risks $5.53 |
| MELI | NO-TRADE | thinnest 0.78 volume, $45.46 stop = 9× budget |
| ILMN | NO-TRADE | not an up-day (−0.37%), below SMA20/50, filter artifact |
| CYTK | NO-TRADE | +11.4% but vol only 1.35, RSI 54.8 no extreme, $6.02 risk |
| MDGL | NO-TRADE | best MACD 0.95, $35.61 risk = 7× budget |
| UNF | NO-TRADE | 0.57 volume, 0.04 MACD: zero participation, zero signal |
| INVA | NO-TRADE | only affordable; flat volume, RSI 45.5, no trend |
| GH | NO-TRADE | intact EMA200 structure, but $10.17 risk, below SMA50 |

Medallion's cut: cross-sectional t = 3.35 is N=1 **in time** (one day's co-movement), zero out-of-sample bars, 0/9 above SMA50, RSI all in the 38–55 dead zone, Bonferroni over 9 tests needs |z|>2.77. Effective N ≈ 2–3 after factor collapse.

---

## 3. Consensus

| ticker | Thorp | Wyckoff | Medallion | Votes | Final |
|---|---|---|---|---|---|
| SYM | NT | NT | NT | 0/3 | NO-TRADE |
| ARWR | NT | NT | NT | 0/3 | NO-TRADE |
| MELI | NT | NT | NT | 0/3 | NO-TRADE |
| ILMN | NT | NT | NT | 0/3 | NO-TRADE |
| CYTK | NT | NT | NT | 0/3 | NO-TRADE |
| MDGL | NT | NT | NT | 0/3 | NO-TRADE |
| UNF | NT | NT | NT | 0/3 | NO-TRADE |
| INVA | NT | NT | NT | 0/3 | NO-TRADE |
| GH | NT | **BUY** | NT | 1/3 | **NO-TRADE** |

**Overrides: none applied.** GH was the one name I considered overriding, and I declined. Reason: the override would have to argue against both dissenting experts on ground that is not chart-based — at $5 risk the order is 0.49 shares of a $158 stock, i.e. either a fractional position or a $5.03 forced breach of the 0.5% clip, and the 17.3%-off-high "intact EMA200" read sits inside a single-day peer M&A rally. Wyckoff's structure read (shakeout 149.79 → no-supply close near high) is genuine; the sizing and the factor exposure kill it, not the pattern.

---

## 4. Orders placed

**None.** `orders: []` written to `v5_inject_current.json`.

Collateral effect, disclosed: the previous board's two orders **HPQ (buy_stop 29.17)** and **LKQ (buy_stop 19.34)** were still `pending`, unfilled after 2 sessions, and neither name appears on today's stage-1 board. Under board-of-record semantics they are de-armed unfilled — neither ever traded, so no P&L impact. Both had closed below their buy-stops on 24 Nov (HPQ 28.90, LKQ 19.09).

---

## 5. Rejects — one reason each

- **SYM** — 13.1% stop distance (one share = $5.03, over budget) and the 2.2× volume is capitulation-range, not demand.
- **ARWR** — below all three MAs with a flat 0.05 MACD histogram; the +9.7% bar is already spent.
- **MELI** — $45.46 risk per share is 9× the $5 sleeve budget; 0.78 volume shows no demand.
- **ILMN** — not an up day (−0.37%), below SMA20/50; EMA200 hold on 0.69 volume is no demand.
- **CYTK** — 10% stop with TP1 67.24 having to clear SMA50 61.33 *and* EMA200 66.18; +11.4% was sector sympathy with no company news.
- **MDGL** — strongest momentum on the board (MACD hist 0.95) but $35.61 risk per share = 7× budget on 0.95 volume.
- **UNF** — 0.57 volume, 0.04 MACD: zero participation, zero signal.
- **INVA** — the only size-viable name (7 sh, $4.48 risk) but flat 0.99 volume, RSI 45.5, and both targets stacked under SMA50 20.37 / EMA200 20.98.
- **GH** — only structurally clean name, but 1/3 expert votes, 0.49 shares at $5 risk, and SMA50 166.47 sits between entry and TP1 172.06.

---

## 6. Falsifiers

No live orders, so nothing to invalidate today. What would change the read:

- **Board-level falsifier:** a *second and third* consecutive session of above-average volume (vol_ratio >1.2) holding above SMA20 across the biotech cohort would upgrade these from Phase A bounce to a confirmed reversal — that is the bar to re-test them, not today's single bar.
- **GH-specific falsifier:** a close back below 149.79 (the shakeout low) kills the Phase 4 reaccumulation read outright; a close above 166.47 (SMA50) on >1.2× volume would make it a legitimate 2-of-3 candidate on a future board.
- **CYTK / MDGL falsifier:** if the biotech bid fades once the Insmed/Sanofi deal spread settles, the entire board's up-day disappears — these are one factor, so they fail together.
- **Sleeve-level falsifier:** if the sleeve's next 20 filled orders show TP2 (2.5R) touches under 5% again, the fixed 2.5R target structure — not the stock selection — is the thing to change.

---

*Sleeve mandate: $1,000, 0.5% risk ($5)/name, max 3 orders. Levels: buy_stop = bar_high + 0.05, stop = bar_low − 0.10, TP1 = 1.2R, TP2 = 2.5R. Files owned this run: `v5_inject_current.json`, this review. The sleeve cron (6282d2f46c82) owns fills, exits and state.*
