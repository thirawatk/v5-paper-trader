# Stage-1 → 3 Experts → V5 Signal Sleeve — 2026-12-08

**Bar date:** 2026-12-07 · **Run:** Tue 2026-12-08 06:30 +07 · **Sleeve:** $1,023.62, flat (0 open positions)
**Verdict:** **Zero orders armed — 0 BUY votes across all 3 experts on both names.** Sleeve stays in cash.

---

## 1. Board — Stage-1 Signals (2)

| Ticker | Universe | Close | Day % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | DD from 52wH | Bar High | Bar Low | Vol Ratio | MACD Hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LQDT | Russell 2000 | 34.31 | +0.62% | 35.8 | 6.8% | 38.17 | 41.55 | 38.13 | −27.5% | 34.85 | 33.72 | 0.84 | +0.03 |
| MMSI | Russell 2000 | 91.09 | +10.04% | 61.1 | 3.0% | 85.86 | 87.57 | 82.68 | −4.0% | 91.50 | 82.61 | 3.47 | +0.23 |

Filter: no GOOGL/GOOG collision, no M&A-flagged name in the stage-1 set. Both names cleared into analysis.

### Derived measurements (verified independently with `/usr/bin/python3`)

| Ticker | CLV (close-location) | Bar Range % | Structural Stop | Stop as % of Price | Stop in ATR | Shares @ $5 Risk |
|---|---|---|---|---|---|---|
| LQDT | 0.522 (mid-bar) | 3.29% | 33.62 | 3.73% | 0.55× | 3 |
| MMSI | 0.954 (top 5%) | 9.76% | 82.51 | 9.92% | 3.30× | **0** |

---

## 2. Expert Verdict Tables

### Thorp Edge-Evaluation

| Ticker | Verdict | Core reasoning |
|---|---|---|
| LQDT | **NO-TRADE** | No identifiable edge. Full bearish stack (9.4% below SMA20, 19.1% below SMA50, 9.3% below EMA200), −27.5% DD. MACD +0.03 is noise, not a reversal trigger. Counter-trend knife-catch; at a realistic <45% WR expectancy is −0.12R. TP1 sits 7.5% below SMA20 supply. Fails the Ultimate Question vs the index. |
| MMSI | **NO-TRADE** | Textbook strong bar (CLV 0.954, 3.47×), but the prescribed geometry is unrunnable: stop = 3.29 ATR, $9.04/share risk → **0 shares** at $5. TP1 102.40 is immediately consumed by a same-day re-rate. Bending stop geometry to force a trade violates the plan's own bar_low rule. |

### Wyckoff 2.0

| Ticker | Verdict | Core reasoning |
|---|---|---|
| LQDT | **NO-TRADE** | CLV 0.522, 3.35% range — indecisive, not an SOS. 0.84× volume = "no demand" signature. Trend-down context, no range formed → no creek to break, no spring candidate. Drift inside a downtrend. |
| MMSI | **NO-TRADE** | CLV 0.954 with no upper shadow and 3.47× volume **is** genuine SOS character — not an upthrust. But +10.0% on a 3.0% ATR is a **climactic-effort** bar, not an initiating SOS; buying a climax at the bar high violates the no-chase rule. Only 4.1% below the 52w high (94.85) = ice directly overhead. Sizing 0.55 shares. **Re-arm only on a backup test holding above 85.86–87.57 on contracting volume** (narrow spread, ≤50% of today's volume), which would support a 2–3% structural stop. |

### Medallion Pattern-Recognition

| Ticker | Verdict | Core reasoning |
|---|---|---|
| LQDT | **NO-TRADE** | CLV 0.522 fails close-location. Volume gate **FAIL** (0.84× < 1.2×). Moved 0.09 ATR — no pattern. Classic de-mining artifact: a low-ATR bid in a beaten-down name is what a screener finds when it scans for anything. |
| MMSI | **NO-TRADE** | Gate + close-location both **PASS** (CLV 0.954, 3.47×, +3.3 ATR expansion, MACD +0.23, RSI only 61.1) — a real buyer, not a GDDY-style fake-out. But: (a) 9.8% bar → 0 shares at $5 risk; (b) effective N ≈ 1, both names are Russell 2000 small caps — one factor bet; (c) n = 1 bar, no t-stat exists; (d) a 3.3-ATR vertical bar is a short-horizon **reversion** candidate, the opposite side of the momentum-long the levels encode. |

---

## 3. Consensus

| Ticker | Thorp | Wyckoff | Medallion | Vote | **Final** |
|---|---|---|---|---|---|
| LQDT | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | **NO-TRADE** |
| MMSI | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | **NO-TRADE** |

**Overrides:** none. No name reached the 2-of-3 gate, so no override was available or needed. The panel was unanimous and the independent arithmetic agrees.

---

## 4. Orders Placed

**None.** `v5_inject_current.json` written with `"orders": []`, `as_of: 2026-12-08`. Zero dollars at risk; sleeve remains in cash at $1,023.62.

---

## 5. Rejects — one reason each

| Ticker | Single reason |
|---|---|
| LQDT | Below-average volume (0.84×) plus mid-bar close (CLV 0.52) under an inverted MA stack — "no demand" drift, not accumulation. |
| MMSI | Bar range 9.76% forces a 9.9% stop = 3.3 ATR → **0 shares** at $5 risk; a real signal this sleeve cannot size. |

### Secondary reject note on MMSI
The strongest candidate on the board and the only one with a genuine demand footprint. It is not a bad stock, it is a bad *order geometry* for a $1,000 sleeve at 0.5% risk. A 9.76% average bar and a 0.5%-risk budget are structurally incompatible. Options:
- Wait for a 2-move setup (backup test above 87.57) that cuts the stop to ~2–3%, restoring 1–2 share sizing.
- Accept that wide-range small caps are out of scope for this sleeve at this risk budget — do not loosen `risk_pct` to force them in.

---

## 6. Falsifiers

No live orders → nothing to invalidate today. Watchlist falsifiers for the two names:

- **MMSI:** If it opens below 87.57 (the SOS line / SMA50) the climactic bar is failed and the Wyckoff read becomes an upthrust — drop it entirely. If it consolidates 2–3 sessions above 87.6 without giving back the gap, the re-arm case strengthens and a tighter structural stop becomes legitimately available.
- **LQDT:** A wide-range bar closing in the top third on ≥1.2× volume would be the first accumulation evidence; until then, any bounce into 38.13 (EMA200) is supply. A close below the 52w low (27.89) confirms the downtrend is intact.

---

## Watchlist sync

`watchlist_extra.txt` → `MMSI`, `LQDT` (both names stay under intraday + 04:30 monitor coverage even with zero BUY votes, because MMSI's re-arm depends on a test bar printing and LQDT needs a volume-expansion bar to become tradeable). No open sleeve positions to carry.
