# 📡 Entry Monitor 3-Expert Review — 01 Jan 2027

Last completed US session: **Thu 31 Dec 2026**. Book **FLAT** — 0 positions, cash **$7,326.71**. 1% risk unit **$73.27** · 4% single-name cap **$293.07**.

| Ticker | Verdict | Action | Entry | Stop | TP1 | TP2 | Size |
|---|---|---|---|---|---|---|---|
| **GDDY** | **MODIFIED — disarmed** (Thorp ARM-gated / Wyckoff ARM / Medallion NO TRADE) | The gate did **not** fire: 92.0% closeLoc on **0.51x** volume = a drift, not demand. Cap costs equal 2.4% of notional = **87% of the $5.90 risk budget** on 2 sh. Stand down | $106.80 (re-arm) | $103.85 (0.83 ATR) | $114.00 (R1 2.44, p_be 29.1%) | $118.00 (R2 3.80) | **0 today** — 2 sh only on a gated fill |
| **ZS** | **MODIFIED — NO TRADE** (re-arm level retired) | 30 Dec bar: high 313.54, closeLoc **23.6%** on 2.00M = upthrust. 31 Dec lower high 310.57. Price sits **45% above the 6m VAH 254.31** — a vacuum. A buy-stop at 313.64 would buy into that vacuum at a 0.90 ATR stop | — | — | — | — | **0** |
| **AMZN** | **NO TRADE** (3/3) | R1 1.11 → **p_be 47.5%** before cost, on a name with **ρ +0.863** = SPY proxy. Shortening of thrust into the 275.60 ceiling (vol 2.25x → 0.46x → 0.62x → 0.66x). Monitor's dip zone 257.94–252.48 sits **below the 6m VPOC 254.39** = buying a value-area breakdown | $275.60 (re-arm) | $267.48 (1.28 ATR) | $285.00 (R1 1.11) | $290.00 | **0** |
| **CRWV** | **NO TRADE** (3/3) | Four-bar closeLoc [95.5, 12.6, 15.5, 20.7] closing at the low on **0.53x** — markdown, no absorption. Monitor stop 44.10 is a fitted parameter; a structural stop at the 6m VPOC 50.41 is **0.25 ATR** = noise width. Untradeable at any level near spot | — | — | — | — | **0** |
| **GEV** | **NO TRADE** (3/3) — unsizeable | Monitor entry **$907.24–$862.28 is 7–14% ABOVE spot** and above the whole recent range (top 834.35). At real prices R1 **0.44 → p_be 69.4%**. And 1 share $796.68 vs the $293.07 cap = 0 shares | — | — | — | — | **0** |
| **FBK** | **WAIT** — documented spring attempt | Undercut prior swing low 42.54 (low **41.56**) and closed back at 42.37 on **2.14x** — the board's largest volume print. But closeLoc **56.2%** is a midpoint close: the direction-blind signature this panel has already convicted twice. RSI_w **23.4**, 17% below the 6m VAL 50.79 | $42.60 (on a reclaim close) | $41.56 (0.85 ATR) | $45.44 (SMA20) | $50.79 (6m VAL) | **0 today** |
| **BCC** | **NO TRADE** (3/3) | 30 Dec closeLoc **2.0%** at 1.71x volume = distribution day, unrepaired by 31 Dec's 54.1% mid-range close. ρ **−0.015** is the most decoupled name on the board, but a falling knife with no support | — | — | — | — | **0** |
| **GOOG** | **NO TRADE** (3/3) | Seven lower highs (298.15 → 278.25), spot **below the 6m VAL 285.75** and 22% under the VPOC 339.29. The 84.2% closeLoc bar came on **0.71x** = a reaction high inside a downtrend | $285.75 (reclaim) | — | — | — | **0** |
| **RDDT** | **NO TRADE** (3/3) | Five descending highs 117.40 → 107.10; closed back under SMA50 104.64 on **1.64x at closeLoc 33.4%** = seller signature | — | — | — | — | **0** |
| **ACMR** | **NO TRADE** (3/3) | New 52-week low, below all three SMAs, closed **under** the 6m VAL 34.97. Monitor's own gate (close > 38.52) is **10% away** | $38.52 (reclaim) | — | — | — | **0** |
| **NVDA / NVDU** | **NO TRADE** (both) | NVDU −2.73% (2x NVDA), ATR 12.6%, ρ **+0.931**. Levered decay, not a setup | — | — | — | — | **0** |
| **Sleeve names** | **INFO ONLY** | ON / DXPE / MTZ / GFS / MCHP / ADI / TXN / VLO / AVGO — V5 sleeve (job 6282d2f46c82) owns entry and exit | — | — | — | — | sleeve |

**Regime gate: FAIL — SPY closed $723.41 (−0.85%), below its SMA50 ($735.76) and below the 6m VAL ($735.37).**
SPY RSI_w 47.5 · ATR $10.84 (1.5%) · closeLoc 44.9% · vol **1.15x**. Four-bar closeLoc 87.6 → 41.7 → 26.7 → 44.9 with volume 0.55 → 0.75 → 0.65 → 0.95 → **1.15**: participation rising into the decline. That is orderly distribution, not capitulation — there is no index spring to buy.

> **Position authority:** `POSITIONS = {}` — this desk holds nothing. No phantom ZS / AMZN lines were quoted and none were sized off.

---

## 🔢 Arithmetic verified before the panel

Wilder-seeded RSI14/ATR14 on 251 daily bars (Yahoo), not the monitor's simple average. Session date confirmed from the bar index: **2026-12-31**.

| Ticker | Spot | RSI(W) | ATR14 | closeLoc | vol | Gate | R1 at gate | p_be | Stop ATR |
|---|---|---|---|---|---|---|---|---|---|
| GDDY | $106.46 | **55.8** | $3.54 | 92.0% | 0.51x | $106.78 | **2.44** | 29.1% | 0.83 |
| ZS | $301.12 | **66.7** | $14.13 | 33.7% | 0.77x | — | — | — | 0.90 (retired) |
| AMZN | $270.02 | **57.9** | $6.35 | 56.6% | 0.66x | $275.60 | **1.11** | 47.5% | 1.28 |
| CRWV | $51.57 | **49.9** | $4.67 | 20.7% | 0.53x | — | — | — | 0.25 (at VPOC) |
| GEV | $796.68 | **51.5** | $33.56 | 50.3% | 0.51x | — | 0.44 real / 2.24 phantom | 69.4% | 0.29–0.64 |
| FBK | $42.37 | **23.4** | $1.22 | 56.2% | **2.14x** | $42.54 | 1.88 | 34.7% | 0.85 |
| BCC | $55.01 | **29.4** | $1.80 | 54.1% | 1.71x | — | — | — | 0.52 |
| GOOG | $277.68 | **46.6** | $7.85 | 84.2% | 0.71x | $285.75 | 0.72 | 58.3% | 0.98 |
| ACMR | $34.88 | **37.0** | $2.58 | 62.2% | 1.26x | $38.52 | 1.06 | 48.4% | 1.75 |
| RDDT | $104.87 | **49.6** | $5.03 | 33.4% | 1.64x | — | — | — | — |
| NVDA | $134.85 | **42.5** | $7.43 | 34.4% | 0.56x | — | — | — | — |

**Measured 10-session correlation vs SPY (computed from overlapping daily returns, not asserted):**
NVDU +0.931 · NVDA +0.929 · TXN +0.927 · ON +0.901 · MCHP +0.898 · GEV +0.885 · ADI +0.882 · GOOG +0.882 · AVGO +0.880 · CRWV +0.872 · AMZN +0.863 · DXPE +0.860 · MTZ +0.811 · FBK +0.795 · MRVL +0.778 · AMKR +0.757 · WTM +0.725 · ACMR +0.717 · OPEN +0.686 · GFS +0.670 · ITRN +0.663 · MKSI +0.655 · VLO +0.599 · RDDT +0.550 · ZS +0.392 · BCC −0.015 · **GDDY −0.416**
Mean |ρ| **0.738** → **N_eff 1.83**. The board is under two bets wearing 27 tickers. Note the 10-session window itself has a standard error near ±0.35 on a single ρ — treat every one of these as an estimate, not a fact.

**The GDDY gate, tested against the 31 Dec bar.** The stop **$103.85** (31 Dec low, top of the rising shelf) still stands — Wyckoff re-checked and confirmed it; it is **not** the monitor's fitted $103.03 and not the old $101.10. R1 **2.44**, p_be **29.1%**, stop 0.83 ATR. But the *entry* gate failed on its volume leg: **0.51x** against a ≥1.2x requirement. A 92% close on half-normal volume is a narrow-range drift, not demand. Medallion additionally flagged the buy-stop itself: **$106.80 is 0.02 above a three-test ceiling that is 0.15 wide (0.04 ATR)** — a fitted number wearing a level.

**Cost drag is now the deciding number on GDDY.** 2.4% round-trip on $106.80 = **$5.13**, against a 2-share risk budget of **$5.90**. Costs eat **87% of the entire risk allowance** on a trade that only pays if it holds to TP1. At 50% win rate net expectancy ≈ +1.57R, but the position is a $5.90 stake on a $7,326 account — **0.08% of equity**. Thorp's sizing conclusion is unchanged: the 4% cap, not the stop, is doing the sizing, and the board cannot compound.

**Volume-gate traps re-confirmed.** FBK **2.14x** closed at **56.2%** of range (midpoint); BCC **1.71x** at 54.1% with a 2.0% bar the day before; RDDT **1.64x** at 33.4%. All three fail the close-location condition. A volume gate without a close-in-range condition fires on sellers' bars — this panel has now convicted that signature three sessions running.

---

## GDDY — $106.46 (+0.93%) — the only structure, and the gate did not fire

| Expert | Call | Key reason |
|---|---|---|
| **Thorp** | ARM, gated — edge is real but the ticket is a stub | ρ **−0.416** is the only genuinely negative correlation on a 27-name board at mean |ρ| 0.738; the counterparty is the index seller forced to liquidate an idiosyncratic name. R1 2.44, p_be 29.1%. But 2 sh = $5.90 risk = **0.08% of equity**, and 2.4% cost drag = **87% of the risk budget**. Only legal ticket on the board |
| **Wyckoff** | ARM, conditional, gate unchanged | The only accumulation on the board: **Acc 6 : Dist 2**, rising shelf of lows 98.32 → 98.84 → 99.82 → 102.68 → 103.08 → 103.94 → **104.51**. Fixed ceiling 106.78 tested 23/30/31 Dec (106.78 / 106.75 / 106.63). **SOS still missing** — 31 Dec is a range-internal bar, 0.51x vol. Stop confirmed at **$103.85–$103.94** (30–31 Dec lows), reject $103.03 as fitted |
| **Medallion** | **NO TRADE** — the entry mechanism is the most fitted number on the board | n=1; 4 bars of evidence; no computable t-stat (Renaissance needs t>3). Volume leg **0.51x vs 1.2x = inactive**. 92% closeLoc is an artifact of a narrow range, not a demand signal. The $106.80 buy-stop sits **0.006 ATR above a 0.04-ATR-thick ceiling** — a print, not a breakout. Requires close > $107.20 AND vol ≥ 1.5x AND closeLoc ≥ 67%, or nothing |

**Verdict: MODIFIED — DISARMED today (2/3 supported the existing arm, but the gate failed and 1/3 rejected the mechanism).**
Gate did not fire: 92.0% closeLoc on **0.51x**. No entry. The armed order stays on the shelf **only** on a close > $106.78 with vol ≥ **1.2x** and closeLoc ≥ **67%**; stop $103.85, TP1 $114.00 (R1 2.44), TP2 $118.00, 2 shares, risk $5.90 (0.08% of book). Medallion's stricter alternative (close > $107.20, vol ≥1.5x, stop ≤ $103.66, require R1 ≥1.5) is the bar to prefer if the name ever gets a second look. 0 shares today.

## ZS — $301.12 (−1.07%) — the re-arm level is retired

| Expert | Call | Key reason |
|---|---|---|
| **Thorp** | NO TRADE — **no edge statement possible** | No stop, no TP, no R. Price is 33 ATR above SMA20 and **4.4% above the 6m VAH 254.31** — air. Any realistic TP gives R1 < 1.0 (p_be 0.583). Cap allows **0.93 shares** → structurally unownable |
| **Wyckoff** | **NO TRADE — retire the 313.64 re-arm** | 30 Dec bar: high 313.54, closeLoc **23.6%** on 2.00M (1.6x) = **upthrust**. 31 Dec lower high 310.57, closeLoc 33.7% confirms supply. Acc 2 : Dist 5. A buy-stop at 313.64 is a buy into a 45%-above-value vacuum *directly after an upthrust* — the two instructions contradict each other |
| **Medallion** | NO TRADE | 1.6x volume with 23.6% closeLoc is the live instance of the direction-blind failure. ρ +0.392 is genuinely decoupled, but the pattern is a failed spike. Nothing within 4% of the trigger |

**Verdict: MODIFIED — NO TRADE, re-arm at $313.64 retired.** Re-qualify only on a spring back into the 6m VAH $254.31 (16% away) — a short structure would need a close < $296.31 with a stop above $313.54 (0.88 ATR), but there is no short mandate on this desk. 0 shares.

## AMZN — $270.02 (−0.67%) — coin-flip payoff on SPY beta

| Expert | Call | Key reason |
|---|---|---|
| **Thorp** | NO TRADE | R1 **1.11** → **p_be 47.5%** before cost, on **ρ +0.863**. The monitor's dip zone 257.94–252.48 is **below the 6m VPOC 254.39** — it buys a value-area breakdown, not a dip |
| **Wyckoff** | NO TRADE | **Acc 4 : Dist 4** — a tied distribution range, not an uptrend. Thrust shortening into 275.60: vol 2.25x → 0.46x → 0.62x → 0.66x. Lows stepping 273.15 → 271.90 → 269.94 → **267.48**. Monitor stop $241.66 = **5.3 ATR** = fitted. Real structural stop is 267.48 (1.28 ATR) |
| **Medallion** | NO TRADE | Both gates fail: 0.66x, closeLoc 56.6%. 4-bar closeLoc [70.2, 71.7, 34.6, 56.6] is decaying, not basing. Dip-buying with no volume gate is the banned pattern |

**Verdict: AGREE with monitor — NO TRADE.** Re-arm only on a close > **$275.60** on ≥1.3x vol with closeLoc ≥67%, stop $267.48, TP1 $285.00.

## CRWV — $51.57 (−4.18%) — marking down off the last shelf

| Expert | Call | Key reason |
|---|---|---|
| **Thorp** | NO TRADE | R1 1.05 → p_be 48.9%; the monitor's 1.50 ATR stop 44.10 would buy a −7% gap-down name. ρ +0.872 |
| **Wyckoff** | NO TRADE | **Acc 1 : Dist 6**. Four-bar closeLoc [95.5, 12.6, 15.5, 20.7] — closing at the low into the 6m VPOC 50.41. No spring (a spring undercuts and recovers; this did the opposite). Structural stop under 50.41 = **0.25 ATR** = inside noise width |
| **Medallion** | NO TRADE | n=1. RSI 49.9 gives no oversold cushion; 0.53x volume gives no capitulation; `entry 50.72` is above the 31 Dec close — buying a name that just closed at 20.7% of its range |

**Verdict: AGREE with monitor — NO TRADE.** No arm. Require two consecutive closes back above $50.72 with closeLoc ≥67% and vol ≥1.2x.

---

## The rest of the board

- **GEV $796.68** — 3/3 NO TRADE. The monitor's "UPTREND entry $907.24–$862.28" is **7–14% above spot and above the whole recent range** (top 834.35) — an entry zone in thin air. At real prices (break 834.35, stop 795.00) R1 = **0.44, p_be 69.4%**. 1 share $796.68 vs the $293.07 cap = **0 shares**. ρ +0.885.
- **FBK $42.37** — **WAIT**, documented spring attempt. Low 41.56 undercut the 42.54 swing low and closed back at 42.37 on **2.14x** — the board's largest print. But closeLoc **56.2%** is a midpoint close, exactly the direction-blind pair already convicted on BCC. RSI_w 23.4, price 17% below the 6m VAL 50.79. No arm on the 31 Dec bar; arm only on a **close > $42.54 with vol ≥1.2x and closeLoc ≥67%** — then buy-stop $42.60, stop $41.56 (0.85 ATR), TP1 $45.44 (SMA20), TP2 $50.79 (6m VAL), 1 sh.
- **BCC $55.01** — 3/3 NO TRADE. 30 Dec closeLoc **2.0%** at 1.71x = distribution day, unrepaired with closeLoc 54.1%. ρ **−0.015** is the most decoupled name on the board, but it is a falling knife: below SMA20 58.06 and SMA50 65.65, RSI_w 29.4, 22% under the VPOC 75.98.
- **GOOG $277.68** — 3/3 NO TRADE. Seven lower highs 298.15 → 278.25; spot **below the 6m VAL 285.75** and 22% under the VPOC 339.29; the 84.2% closeLoc bar came on **0.71x**. Reclaim only > $285.75 on ≥1.2x.
- **RDDT $104.87** — 3/3 NO TRADE. Five descending highs 117.40 → 107.10; closed back under SMA50 104.64 on **1.64x at closeLoc 33.4%** = seller signature. 6m VPOC 95.40 is the magnet below.
- **ACMR $34.88** — 3/3 NO TRADE. New 52-week low, below all three SMAs, closed **under** the 6m VAL 34.97; monitor's own gate (close > 38.52) is 10% away.
- **NVDA $134.85 / NVDU $41.64** — NO TRADE. NVDU −2.73% (2× NVDA), ATR 12.6%, ρ **+0.931**. Levered decay is not a setup.
- **OPEN $1.14** — the dedicated break alert (job 8bde3f598c38) has **not** fired: state file shows `break.in_zone=false`, `reclaim.in_zone=false`, no alert date. Still no trigger. Cost basis for the OPEN position remains unknown and it is not part of this desk's flat book.
- **Sleeve names** (ON, DXPE, MTZ, GFS, MCHP, ADI, TXN, VLO, AVGO) — informational only; the V5 sleeve (job 6282d2f46c82) owns entry and exit. DXPE 1.46x, VLO 0.75x — no sleeve-level action from this panel.

---

## The Ultimate Question — and the scorecard

**Is any of this better than buying and holding SPY? No.**
SPY is below its SMA50 and its 6m VAL with volume rising into the fall, so the index itself is not a buy. Within that tape the only legal ticket is a **$5.90 risk (0.08% of equity)** stub whose 2.4% round-trip cost consumes **87% of its own risk budget**. A 1.27-ATR SPY move (1.88%, ~$137.75 on the full book) beats the entire board's gross. Thorp's litmus test fails; the correct action is cash.

**8-dimension scorecard: 21/40 — below the 25 threshold. NO BOARD ARM; no order live.**

| Dimension | Score | Note |
|---|---|---|
| Logical basis | 3 | Only GDDY has a mechanism (ρ −0.416, uncorrelated counterparty); the rest is trend-following on SPY beta |
| Statistical significance | 2 | Zero forward-tested trades; **N_eff 1.83**; 10-session ρ has ±0.35 SE; 4-bar patterns are single observations |
| Cost-adjusted expectancy | 2 | 2.4% drag = 87% of GDDY's risk budget; AMZN inside the drag; CRWV/GEV negative |
| Robustness | 2 | Regime gate FAIL; SPY below SMA50 and VAL, participation rising into weakness |
| Capacity | 4 | Large caps, deep liquidity — the one high score |
| Backtest integrity | 2 | No out-of-sample; 31 names × 4 setups ≈ 124 looks/session → **~1.55 expected spurious hits**, which is exactly what the "excited" names could be |
| Paper trade validation | 1 | Flat book, no forward record |
| Risk/reward | 3 | GDDY 2.44 structural; CRWV/GEV/ZS break; nothing else armable |

**Final: 0 positions, cash $7,326.71. No live orders.** One name on the shelf — GDDY buy-stop $106.80, stop $103.85, TP1 $114.00, TP2 $118.00, 2 shares, armed **only** on a close > $106.78 with vol ≥1.2x and closeLoc ≥67%. FBK is a documented spring attempt one confirm bar away (close > $42.54, vol ≥1.2x, closeLoc ≥67%). ZS's 313.64 re-arm is **retired**. Everything else WAIT.
