# Stage-1 → 3 Experts — V5 Signal Sleeve Review

- **Run:** 2026-11-27 06:30 +07 (Fri)
- **Board:** 24 signals from the 2-stage monitors
- **Data:** 25 Nov 2026 close (`bar_date` 2026-11-25 on every row). 26 Nov was Thanksgiving — no session. Next session is the half-day Fri 27 Nov.
- **Sleeve:** $1,000, 0.5% risk per name ($5), max 3 orders.
- **Outcome:** **0 orders — zero-trade day.** No name reached the 2-of-3 buy gate; no override applied.

## 0. Filter step

| Check | Result |
|---|---|
| GOOGL vs GOOG duplicate | Neither present — nothing dropped |
| >25% one-session mover (M&A screen) | Largest move ROCK +4.52% — no name triggered the check |
| Candidates retained | 24 of 24 |

## 1. Stage-1 board

| Ticker | Universe | Close | Day % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | DD 52w % | Bar high | Bar low | Vol ratio | MACD hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FIS | S&P 500 | 27.64 | +1.88 | 38.7 | 4.5 | 30.17 | 33.13 | 42.29 | -59.6 | 27.96 | 26.85 | 0.68 | 0.02 |
| ROCK | Russell 2000 | 30.50 | +4.52 | 43.3 | 8.0 | 32.85 | 36.74 | 42.48 | -47.9 | 31.11 | 27.78 | 0.78 | 0.14 |
| ACAD | Russell 2000 | 18.31 | +0.16 | 43.8 | 6.5 | 19.01 | 20.25 | 22.82 | -40.9 | 18.53 | 17.80 | 0.51 | 0.05 |
| BEAM | Russell 2000 | 23.83 | -1.77 | 49.3 | 7.5 | 24.43 | 24.64 | 26.55 | -37.7 | 24.00 | 22.38 | 0.85 | 0.05 |
| WIX | Russell 2000 | 67.82 | +3.16 | 47.5 | 7.4 | 69.12 | 73.53 | 78.16 | -37.6 | 69.52 | 63.02 | 0.68 | 0.06 |
| TEAM | NASDAQ 100 | 144.39 | +2.54 | 34.4 | 7.1 | 158.87 | 185.01 | 148.60 | -37.2 | 146.00 | 134.76 | 0.58 | 0.27 |
| LOPE | Russell 2000 | 114.59 | +0.92 | 32.6 | 4.4 | 124.47 | 143.31 | 152.05 | -37.1 | 117.45 | 112.30 | 0.86 | 0.45 |
| BA | S&P 500 | 164.53 | +0.57 | 39.6 | 3.2 | 168.91 | 181.46 | 202.52 | -35.3 | 165.95 | 159.55 | 0.76 | 0.04 |
| TRMB | S&P 500 | 55.25 | +1.17 | 46.0 | 3.3 | 56.47 | 58.50 | 60.82 | -34.6 | 55.50 | 53.33 | 0.96 | 0.05 |
| LGIH | Russell 2000 | 43.49 | +3.87 | 51.5 | 4.9 | 43.11 | 44.59 | 49.91 | -34.4 | 44.15 | 40.77 | 0.65 | 0.12 |
| NTRA | Russell 2000 | 301.33 | +0.84 | 38.5 | 7.2 | 329.94 | 372.61 | 294.08 | -31.1 | 303.83 | 283.72 | 0.66 | 0.25 |
| CARR | S&P 500 | 53.90 | +2.24 | 51.0 | 3.5 | 53.28 | 54.61 | 59.64 | -29.8 | 54.32 | 51.62 | 0.82 | 0.09 |
| CCS | Russell 2000 | 53.43 | +3.03 | 49.9 | 4.4 | 52.75 | 56.04 | 60.45 | -29.7 | 53.90 | 50.93 | 0.99 | 0.24 |
| AGIO | Russell 2000 | 31.50 | +1.42 | 50.6 | 5.2 | 30.73 | 32.48 | 32.75 | -28.6 | 31.61 | 29.96 | 0.80 | 0.05 |
| SNDR | Russell 2000 | 28.74 | +2.42 | 44.4 | 2.7 | 28.87 | 30.47 | 31.26 | -26.8 | 28.75 | 27.66 | 0.90 | 0.03 |
| JBHT | S&P 500 | 227.92 | +1.99 | 51.1 | 2.9 | 224.86 | 227.52 | 236.39 | -24.0 | 229.16 | 219.69 | 0.69 | 0.07 |
| PLTR | Russell 2000 | 163.59 | +1.50 | 45.1 | 5.6 | 166.31 | 182.54 | 162.13 | -23.2 | 164.75 | 151.51 | 0.83 | 0.33 |
| SRE | S&P 500 | 79.09 | +0.42 | 46.6 | 1.8 | 79.98 | 80.62 | 85.75 | -21.7 | 79.60 | 78.46 | 0.66 | 0.06 |
| RVMD | Russell 2000 | 175.67 | -3.04 | 47.4 | 5.5 | 179.56 | 188.40 | 162.78 | -21.7 | 179.10 | 170.76 | 0.96 | 0.53 |
| TILE | Russell 2000 | 32.22 | +2.55 | 46.3 | 5.3 | 33.20 | 34.44 | 32.57 | -21.1 | 32.34 | 30.72 | 0.87 | 0.12 |
| GPC | S&P 500 | 123.88 | +2.15 | 50.6 | 2.8 | 122.90 | 125.67 | 123.38 | -18.3 | 124.64 | 119.26 | 1.01 | 0.08 |
| FANG | S&P 500 | 180.15 | +2.30 | 44.6 | 2.9 | 183.36 | 189.39 | 186.42 | -16.9 | 181.42 | 174.96 | 0.87 | 0.14 |
| ZD | Russell 2000 | 50.47 | -0.14 | 40.9 | 4.1 | 51.81 | 54.78 | 49.72 | -16.6 | 51.25 | 49.62 | 0.92 | 0.05 |
| NMIH | Russell 2000 | 39.46 | +0.33 | 45.7 | 3.6 | 40.21 | 40.60 | 40.59 | -15.6 | 39.97 | 39.15 | 0.90 | 0.07 |

**Tape read:** 1/24 above SMA50 (JBHT), 5/24 above EMA200 (NTRA, PLTR, RVMD, GPC, ZD), median drawdown -30%. This is a deep-drawdown bounce board, not a trend board.

## 2. Expert verdicts

### 2a. Thorp edge evaluation
Edge framing: a one-bar demand print into a downtrend has no proven expectancy — the only defensible version is a defined-risk probe where the stop is tight relative to ATR and the first target lands under nearby supply.

| Ticker | Verdict | Buy stop | Stop | TP1 | TP2 | Reason |
|---|---|---|---|---|---|---|
| FIS | NO | — | — | — | — | Deepest DD, all MAs overhead, 0.68 vol — no demand |
| ROCK | NO | — | — | — | — | 1.43 ATR risk, thin volume, broken chart |
| ACAD | NO | — | — | — | — | 0.51 vol, +0.16% — no participation |
| BEAM | NO | — | — | — | — | Closed red; gap-down recovery is not an up trigger bar |
| WIX | NO | — | — | — | — | 6.65/share risk; TP1 77.55 above SMA50 73.53 |
| TEAM | NO | — | — | — | — | RSI 34, 11.39/share risk, below every MA |
| LOPE | NO | — | — | — | — | Closed at 0.44 of range — sellers capped the bounce |
| BA | NO | — | — | — | — | 6.55/share risk on +0.57% bar, no volume |
| TRMB | **BUY** | 55.55 | 53.23 | 58.33 | 61.35 | 1.27 ATR risk, 0.96 vol, TP1 at SMA50 |
| LGIH | NO | — | — | — | — | 1.66 ATR stop; TP1 48.44 far above SMA50 44.59 |
| NTRA | NO | — | — | — | — | 20.26/share risk outsized for a 0.5% probe |
| CARR | NO | — | — | — | — | TP1 57.79 above SMA50 54.61 caps 1.2R |
| CCS | NO | — | — | — | — | TP1 57.69 above SMA50 56.04 — target into supply |
| AGIO | NO | — | — | — | — | TP1 33.82 must clear EMA200 32.75 on thin 0.80 vol |
| SNDR | **BUY** | 28.80 | 27.56 | 30.29 | 31.90 | Closed at range high 0.99; TP1 under SMA50 30.47 |
| JBHT | NO | — | — | — | — | 9.62/share risk against a 2.9% ATR |
| PLTR | **BUY** | 164.80 | 151.41 | 180.87 | 198.28 | Holds EMA200, MACD 0.33 best, TP1 under SMA50 |
| SRE | NO | — | — | — | — | Utility +0.42%, close 0.55 — no impulse |
| RVMD | NO | — | — | — | — | Down 3.04% bar, no up trigger despite MACD 0.53 |
| TILE | NO | — | — | — | — | TP1 34.51 just above SMA50 34.44 — target into supply |
| GPC | NO | — | — | — | — | 5.53/share risk, +2.15% into SMA50 125.67 cap |
| FANG | NO | — | — | — | — | 6.61 risk; TP1 189.40 capped by SMA50 189.39 |
| ZD | NO | — | — | — | — | Red bar, close 0.52 — sellers own it |
| NMIH | NO | — | — | — | — | Close 0.38, +0.33% — bounce stalled in lower half |

Top 3: PLTR (only name holding EMA200), SNDR (0.99 range close), TRMB (tightest stop, 1.27 ATR).
Reverse trigger: a close back under the trigger bar low before entry means the demand bar failed — stand down.

### 2b. Wyckoff 2.0
Context: every name is in markdown / early Phase-B at best — no completed accumulation structure exists on one bar. Credit given only for a genuine SOS bar (wide range, close in upper third, volume at/above average) reclaiming the Creek (SMA20).

| Ticker | Verdict | Buy stop | Stop | TP1 | TP2 | Reason |
|---|---|---|---|---|---|---|
| FIS | NO | — | — | — | — | Low-volume drift 0.68, 8% below SMA20 — no demand |
| ROCK | NO | — | — | — | — | 11% wide bar on 0.78 vol — churn, not SOS |
| ACAD | NO | — | — | — | — | Volume 0.51, weakest in set — no demand |
| BEAM | NO | — | — | — | — | Down bar -1.77%; high close is absorption, not SOS |
| WIX | NO | — | — | — | — | Light 0.68 volume on wide bar — no confirmation |
| TEAM | NO | — | — | — | — | 0.58 vol, 9% below SMA20 — markdown bounce |
| LOPE | NO | — | — | — | — | Closes 0.44 of bar, RSI 32.6 — supply in control |
| BA | NO | — | — | — | — | 0.76 vol, below SMA20 — no SOS bar |
| TRMB | NO | — | — | — | — | 0.96 vol but entry tests SMA20 Creek from below |
| LGIH | NO | — | — | — | — | +3.87% on 0.65 vol — low-volume drift, not demand |
| NTRA | NO | — | — | — | — | 0.66 vol, 8.7% below SMA20; 6.7% risk, tiny size |
| CARR | NO | — | — | — | — | 0.82 vol, closes into SMA50 Ice — no expansion |
| CCS | **BUY** | 53.95 | 50.83 | 57.69 | 61.75 | Highest-volume up bar 0.99, reclaims SMA20, MACD 0.24 leads |
| AGIO | **BUY** | 31.66 | 29.86 | 33.82 | 36.16 | Close 0.93 of bar, holds SMA20, coiled 3% under EMA200 |
| SNDR | NO | — | — | — | — | Closes at high but 0.90 vol under SMA20 Creek |
| JBHT | NO | — | — | — | — | Above SMA20/50 but 0.69 vol — low-volume drift |
| PLTR | NO | — | — | — | — | 8% wide bar, 0.83 vol — volatile churn, 8.2% risk |
| SRE | NO | — | — | — | — | Closes 0.55 of tiny bar on 0.66 vol — no signal |
| RVMD | NO | — | — | — | — | Down bar -3.04%, closes 0.59 — SOW, distribution |
| TILE | NO | — | — | — | — | 0.87 vol but 3% below SMA20 — overhead Creek |
| GPC | **BUY** | 124.69 | 119.16 | 131.33 | 138.51 | SOS bar, volume 1.01, holds EMA200 and SMA20 |
| FANG | NO | — | — | — | — | 0.87 vol, below SMA20 and SMA50 — no reclaim |
| ZD | NO | — | — | — | — | Flat bar closing mid-range, below SMA20 — no trigger |
| NMIH | NO | — | — | — | — | Closes 0.38 of bar, below SMA20 — supply intact |

Top 3: GPC, CCS, AGIO.
Reverse trigger: a close back below SMA20 on expanding volume, or a rejection above the buy-stop that closes under the trigger bar high (upthrust) — cancel or exit.

### 2c. Medallion pattern recognition
Test applied: does the signal repeat across the cross-section, survive cost-adjusted expectancy, and improve the sleeve's expected Sharpe vs cash? One-bar reclaims are not a validated pattern.

| Ticker | Verdict | Reason |
|---|---|---|
| FIS | NO | Deep downtrend, below all MAs, weakest MACD — bounce is noise |
| ROCK | NO | Top gainer but 8% ATR, below every MA — unexecutable |
| ACAD | NO | Volume 0.51, flat +0.16%, no reclaim |
| BEAM | NO | Down 1.8% in downtrend, below SMA20 — bounce failed |
| WIX | NO | Closed low in range, below SMA20; 6.65 risk/share |
| TEAM | NO | RSI 34, 14 points below SMA20, volume 0.58 |
| LOPE | NO | RSI 33, -37% from high — oversold alone is not signal |
| BA | NO | Below all MAs, 0.76 volume — bounce lacks thrust |
| TRMB | NO | Strong close but below SMA20/50/200 — no reclaim |
| LGIH | NO | SMA20 reclaim on 0.65 volume; single name, no breadth |
| NTRA | NO | Above EMA200 but $20 risk/share; sizing negligible |
| CARR | NO | Reclaims SMA20 on 0.82 volume; below SMA50, unconfirmed |
| CCS | NO | Best MACD reclaim but below EMA200; lone name |
| AGIO | NO | SMA20 reclaim, MACD weak 0.05; no volume support |
| SNDR | NO | Closed at bar high but below SMA20 — no reclaim |
| JBHT | NO | Only SMA20+SMA50 reclaim, but volume 0.69 too thin |
| PLTR | NO | Above EMA200, MACD 0.33, yet below SMA20; $13 risk |
| SRE | NO | ATR 1.8%, volume 0.66 — defensive drift, no impulse |
| RVMD | NO | Fell 3% with highest MACD; bounce failed |
| TILE | NO | Below SMA20 and EMA200; 5.3% ATR is noise |
| GPC | NO | Only SMA20+EMA200 name, volume 1.01; n=1, not a pattern |
| FANG | NO | Below SMA20, no reclaim, 2.9% ATR — unconfirmed |
| ZD | NO | Down day, RSI 41, below SMA20 — no impulse |
| NMIH | NO | Flat +0.33%, below SMA20; tight risk, no signal |

Top 3: **NO TRADE DAY** — 2/24 pass the SMA20-reclaim + close-at-high + volume + MACD confluence, 1/24 above SMA50, 5/24 above EMA200.
Reverse trigger: a close above SMA20 on volume ≥1.0 in at least 8 of 24 names (vs 2 today) would flip this to BUY.

## 3. Consensus

| Ticker | Thorp | Wyckoff | Medallion | Buys | Final |
|---|---|---|---|---|---|
| FIS | NO | NO | NO | 0/3 | no-trade |
| ROCK | NO | NO | NO | 0/3 | no-trade |
| ACAD | NO | NO | NO | 0/3 | no-trade |
| BEAM | NO | NO | NO | 0/3 | no-trade |
| WIX | NO | NO | NO | 0/3 | no-trade |
| TEAM | NO | NO | NO | 0/3 | no-trade |
| LOPE | NO | NO | NO | 0/3 | no-trade |
| BA | NO | NO | NO | 0/3 | no-trade |
| TRMB | BUY | NO | NO | 1/3 | **no-trade** |
| LGIH | NO | NO | NO | 0/3 | no-trade |
| NTRA | NO | NO | NO | 0/3 | no-trade |
| CARR | NO | NO | NO | 0/3 | no-trade |
| CCS | NO | BUY | NO | 1/3 | **no-trade** |
| AGIO | NO | BUY | NO | 1/3 | **no-trade** |
| SNDR | BUY | NO | NO | 1/3 | **no-trade** |
| JBHT | NO | NO | NO | 0/3 | no-trade |
| PLTR | BUY | NO | NO | 1/3 | **no-trade** |
| SRE | NO | NO | NO | 0/3 | no-trade |
| RVMD | NO | NO | NO | 0/3 | no-trade |
| TILE | NO | NO | NO | 0/3 | no-trade |
| GPC | NO | BUY | NO | 1/3 | **no-trade** |
| FANG | NO | NO | NO | 0/3 | no-trade |
| ZD | NO | NO | NO | 0/3 | no-trade |
| NMIH | NO | NO | NO | 0/3 | no-trade |

**No name reached 2/3. No override applied** — every candidate would have required overruling two desks, which defeats the gate rather than exercising judgment.

### Why the six 1/3 names fail on the numbers

| Ticker | Close in bar range | Risk $/sh | Risk / ATR | Buy stop | Stop | TP1 | TP2 | TP1 % away | Nearest MA above entry | Gap to it |
|---|---|---|---|---|---|---|---|---|---|---|
| CCS | 0.84 | 3.12 | 1.33 | 53.95 | 50.83 | 57.69 | 61.75 | +6.9% | SMA50 56.04 | +3.9% |
| AGIO | 0.93 | 1.80 | 1.09 | 31.66 | 29.86 | 33.82 | 36.16 | +6.8% | SMA50 32.48 | +2.6% |
| GPC | 0.86 | 5.53 | 1.58 | 124.69 | 119.16 | 131.33 | 138.51 | +5.3% | SMA50 125.67 | +0.8% |
| TRMB | 0.89 | 2.32 | 1.28 | 55.55 | 53.23 | 58.33 | 61.35 | +5.0% | SMA20 56.47 | +1.7% |
| SNDR | 0.99 | 1.24 | 1.59 | 28.80 | 27.56 | 30.29 | 31.90 | +5.2% | SMA20 28.87 | +0.2% |
| PLTR | 0.91 | 13.39 | 1.45 | 164.80 | 151.41 | 180.87 | 198.28 | +9.8% | SMA20 166.31 | +0.9% |

Reading: GPC, TRMB, SNDR and PLTR all trigger a stop-order entry within 1.7% of overhead supply (SMA20/SMA50), so the first 1.2R leg has to punch through the level that just rejected them. CCS has the cleanest geometry of the six but is the only one of them whose top-two desk read is "lone name"; AGIO's demand bar is on 0.80 volume with MACD 0.05. Neither is a 2/3 name today.

## 4. Orders placed

**None.** `v5_inject_current.json` was written with `orders: []` (`as_of` 2026-11-27).

De-arm consequence (board-of-record rule): the two pending orders from the 26 Nov board are removed —
- `CCS-2026-11-26` (buy stop 53.95, stop 50.84, sessions_waiting 1, last bar 2026-11-25, no fill)
- `AGIO-2026-11-26` (buy stop 31.66, stop 29.86, sessions_waiting 1, last bar 2026-11-25, no fill)

No session traded between that board and this one (26 Nov holiday), so neither order was ever live in the market. The sleeve state file was read for status only — **not modified**. Sleeve holds no positions.

## 5. Rejects — single reason each

- **FIS** — 0.68 volume, price under every MA: no demand bar.
- **ROCK** — 1.43 ATR risk on 0.78 volume, below every MA: unexecutable.
- **ACAD** — 0.51 volume, +0.16%: no participation.
- **BEAM** — red bar (-1.77%): failed bounce, high close is absorption.
- **WIX** — 6.65 risk/share, close mid-range on 0.68 volume.
- **TEAM** — RSI 34, 11.39 risk/share, 0.58 volume, below all MAs.
- **LOPE** — closed at 0.44 of range, RSI 32.6: supply in control.
- **BA** — 6.55 risk/share for +0.57% on 0.76 volume.
- **TRMB** — Thorp only; entry tests SMA20 56.47 from below.
- **LGIH** — +3.87% on 0.65 volume: drift, and TP1 48.44 is far above SMA50 44.59.
- **NTRA** — 20.26 risk/share implies 0.25 shares: size is noise.
- **CARR** — buy stop 54.37 sits 0.4% under SMA50 54.61: triggers into Ice.
- **CCS** — Wyckoff only; TP1 57.69 is 2.9% above SMA50 56.04 and Medallion counts it a lone name (1/24 above SMA50).
- **AGIO** — Wyckoff only; 0.80 volume, MACD 0.05, TP1 33.82 above EMA200 32.75.
- **SNDR** — Thorp only; buy stop 28.80 is 0.2% under SMA20 28.87: triggers into resistance.
- **JBHT** — 9.62 risk/share on 0.69 volume.
- **PLTR** — Thorp only; 13.39 risk/share (8.1% stop), 0.83 volume, entry into SMA20 166.31.
- **SRE** — 1.8% ATR, close 0.55: no impulse.
- **RVMD** — -3.04% SOW bar closing at 0.59.
- **TILE** — buy stop 32.39 is 0.6% under SMA20 32.57.
- **GPC** — Wyckoff only; buy stop 124.69 is 0.8% under SMA50 125.67 and risk is 5.53/share.
- **FANG** — buy stop 181.47 is 1.0% under SMA20 183.36, 6.61 risk/share.
- **ZD** — red bar, close 0.52, below SMA20.
- **NMIH** — close at 0.38 of range: no demand bar.

## 6. Falsifiers (no live orders — these are the re-arm tests)

- **Board-level:** the gate stays shut while breadth is 1/24 above SMA50. It re-opens when ≥8/24 print a close above SMA20 on ≥1.0 volume (Medallion's own flip condition). Nothing else about this board matters more than that.
- **CCS:** invalid if it closes back under SMA20 52.75 on ≥1.0 volume, or triggers and closes below 53.43 (failed breakout / upthrust).
- **AGIO:** invalid if it closes under SMA20 30.73, or a trigger bar prints volume <0.9.
- **GPC:** invalid on rejection at SMA50 125.67 — a close back under EMA200 123.38 after the trigger kills the SOS bar.
- **TRMB:** invalid on a close back under 55.25 while SMA20 56.47 holds above.
- **SNDR:** invalid on rejection at SMA20 28.87 — the buy stop sits inside that level.
- **PLTR:** invalid on a close below EMA200 162.13; that is the entire thesis of the Thorp buy.

## 7. Process note

This board is materially the same data as the 26 Nov board (same `bar_date` 2026-11-25; only vol_ratio and high/low revisions moved). On that identical input the panel went from two 2/3 approvals (CCS, AGIO) to zero: Wyckoff kept both, Thorp has now flagged the TP1-vs-supply geometry on both, and Medallion flipped to a breadth-based no-trade. Per the gate, the orders de-arm. If the same bar keeps producing different verdicts, the fix belongs in the prompt (a stability rule that carries an approved order until a new session prints), not in ad-hoc overrides here.
