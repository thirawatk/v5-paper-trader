# 📡 Entry Monitor — Thu 31 Dec 2026 21:30 ICT (intraday)

**Mode: FAST** · Book: **FLAT** (0 positions) · cash **$7,326.71** · 1% risk unit **$73.27** · 4% single-name cap **$293.07** · last completed session = **Wed 30 Dec 2026**

Authority for every level below = **31 Dec 04:30 FULL 3-expert review**. This fire records tape drift only — every core name prints vol ≤0.26x (08:31 CDT, pre-NYE holiday tape), so no gate is reachable on an incomplete bar.

## Summary table

| Ticker | Price | Δ% | RSI | Vol | Verdict | Entry / Trigger | Stop | TP | Status |
|---|---:|---:|---:|---:|---|---|---:|---:|---|
| GOOG | $277.45 | -0.34% | 58.7 | 0.03x | NO TRADE | close > $292.66 on ≥1.5x, closeLoc ≥67% | — | — | 1.75 ATR from trigger; below SMA20 $277.65 |
| RDDT | $106.53 | -0.99% | 70.2 | 0.02x | NO TRADE | — | — | — | 5🔴/0🟢; highs stepping down 117.40→108.01 |
| GDDY | $105.48 | +0.09% | 56.4 | 0.26x | **ARMED (gated)** | close > **$106.78** on **≥1.2x** vol AND **closeLoc ≥67%** → buy-stop $106.80 | **$103.85** (0.81 ATR) | $114 (R1 2.44, p_be 29.1%) / $118 (R2 3.37) | **$1.30 / 0.36 ATR below gate on 0.26x → no action**; 2 sh, risk $5.90 |
| NVDU | $42.43 | -0.89% | 57.8 | 0.05x | NO TRADE | — | — | — | 2× NVDA, ρ +0.943 — levered decay |
| ZS | $306.71 | +0.76% | 82.4 | 0.02x | NO TRADE (re-arm gated) | close > **$313.64** on **≥1.2x** vol AND closeLoc ≥60% | $300.90 (0.90 ATR) | — (no TP until entry) | 0.49 ATR below retrigger on a 0.02x bar |
| BCC | $54.72 | -0.55% | 16.1 | 0.01x | **FLAGGED FALSE SIGNAL** | short trigger < $54.08 (not a buy) | — | — | Dec-30 1.96x bar closed at 2.0% of range = seller, not spring |
| FBK | $42.81 | -2.15% | 26.9 | 0.04x | NO TRADE | — | — | — | RSI 26.9, no stopping volume; 6m VPOC 23% above |
| AMZN | $271.28 | -0.21% | 82.2 | 0.02x | NO TRADE | close > $275.60 on ≥1.3x vol | $266.50 (1.40 ATR) | $285 (R1 1.03, p_be 49.2%) / $290 (R2 1.58) | R1 = coin flip; **monitor dip plan $257.94–$252.48 STALE/retired**; 0.67 ATR to gate |
| MRVL | $157.29 | -0.42% | 59.7 | 0.02x | NO TRADE | — | — | — | below SMA50 $165.58 |
| GEV | $803.76 | -0.41% | 78.2 | 0.01x | NO TRADE — unsizeable | gate $869.93 (1.91 ATR away) | $790.73 (2.36 ATR) | $1052.78 (R1 2.24, p_be 30.9%) | 1 sh = $804 > $293 cap → **0 size**; monitor entry $907/$862 sits ABOVE spot |
| MKSI | $186.93 | -0.03% | 46.6 | 0.00x | NO TRADE | plan RETIRED | — | — | below SMA50 $202.06 — monitor 'STOP ZONE' stale |
| OPEN | $1.12 | -1.32% | 58.2 | 0.02x | penny (separate job) | break ≤$1.09 / reclaim ≥$1.44 (job 8bde3f598c38) | — | — | job 8bde3f598c38 owns it |
| ACMR | $35.39 | +0.08% | 42.5 | 0.02x | 🔴 WAIT | green close > SMA20 $38.55 | — | — | knife — no market-buy; no climax/absorption |
| AMKR | $29.73 | -0.34% | 49.0 | 0.03x | NO TRADE | — | — | — | below SMA50 $34.21 |
| CRWV | $53.29 | -0.98% | 63.9 | 0.04x | NO TRADE (R1 fatal) | re-arm > $58.08 closeLoc ≥67% ≥1.0x | $53.20 (1.02 ATR) | $62.00 (R1 **0.80**, p_be 55.6%) | R1 < 1.0 = structurally unprofitable |
| WTM | $2,011.01 | -0.62% | 32.5 | 0.73x | untradeable | — | — | — | 1 sh >> $293 cap → 0 size |
| ITRN | $53.37 | 0.00% | 84.3 | 0.04x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve owns |
| NVDA | $135.92 | -0.55% | 60.0 | 0.03x | NO TRADE | — | — | — | below SMA50 $161.00 |
| ON | $66.37 | -0.23% | 59.5 | 0.01x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |
| DXPE | $150.00 | -4.17% | 44.8 | 0.01x | sleeve (info) | job 6282d2f46c82 | — | — | −4.17% bar = down bar |
| MTZ | $187.96 | -0.01% | 68.7 | 0.01x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |
| GFS | $37.93 | -0.18% | 56.5 | 0.01x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |
| MCHP | $65.89 | -0.02% | 73.3 | 0.00x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |
| ADI | $355.00 | +0.12% | 63.1 | 0.00x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |
| TXN | $287.02 | -0.02% | 60.3 | 0.01x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |
| VLO | $379.41 | +1.14% | 71.8 | 0.01x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |
| AVGO | $390.38 | -0.84% | 77.1 | 0.01x | sleeve (info) | job 6282d2f46c82 | — | — | sleeve watch |

**No exit signals — nothing is held.** `POSITIONS = {}` in `monitor_entries.py`; sleeve state `v5_paper_state_x.json` reports `positions: []`, `pending: []` (capital $1,020.94, last run 31 Dec 18:05 ICT). Sleeve names are informational only — job 6282d2f46c82 owns their entries and exits.

---

## Monitor alerts (verbatim, 21:30 ICT)

```
**📡 Entry Monitor — Thu 31 Dec 2026 21:30 ICT**

📡 **GDDY Entry Monitor**
Price: $105.48 (+0.09%) | RSI: 56.4 | Vol: 0.26x
SMA 20: $102.09 | SMA 50: $106.41 | SMA 100: $102.55
5d: 2🔴/3🟢
• 📏 Testing SMA 50 support at $106.41
• 🚀 Bounce from SMA 20 — 2d green streak, RSI 56.4

📍 **VERDICT: ⏳ MONITOR** | Regime: BOUNCE

📡 **AMZN Entry Monitor**
Price: $271.28 (-0.21%) | RSI: 82.2 | Vol: 0.02x
SMA 20: $262.36 | SMA 50: $258.92 | SMA 100: $257.73
5d: 4🔴/1🟢
• 📈 MACD hist turned positive (1.31) — entry confirmation per approved plan

📍 **VERDICT: 🟢 UPTREND** | Entry on dip: $257.94–$252.48 | Stop: $241.91 | TP: $275.6

📡 **GEV Entry Monitor**
Price: $803.76 (-0.41%) | RSI: 78.2 | Vol: 0.01x
SMA 20: $775.07 | SMA 50: $795.1 | SMA 100: $877.65
5d: 4🔴/1🟢
• 📏 Testing SMA 50 support at $795.10 — stronger entry

📍 **VERDICT: 🟢 UPTREND** | Entry on dip: $907.24–$862.28 | Stop: $790.73 | TP: $1052.78

📡 **ACMR Entry Monitor**
Price: $35.39 (+0.08%) | RSI: 42.5 | Stoch: 6.4 | Vol: 0.02x
SMA 20: $38.55 | SMA 50: $43.34 | SMA 100: $58.35
5d: 3🔴/2🟢
• 📏 At/near 78.6% retrace $45.93 — deep support, no entry without reversal trigger

📍 **VERDICT: 🔴 WAIT** | DOWNTREND below all SMAs | Needs green close > SMA20 $38.55 | Knife — no market-buy
```

---

## Pending decisions (FAST — authority = 31 Dec 04:30 FULL 3-expert review)

**Position lines: NONE.** Book is FLAT — every verdict above is an entry observation, not an exit flag.

- **GDDY — NO ACTION; the only armed order on the board.** $105.48 (+0.09%), **0.36 ATR / $1.30 below the $106.78 gate on a 0.26x bar** = a drift, not a breakout. Experts arm a buy-stop **$106.80** only on a completed close > $106.78 with **vol ≥1.2x AND closeLoc ≥67%**. Stop **$103.85** (31 Dec bar low, top of the rising shelf 98.32→99.41→102.68→103.08→103.94→104.79 — re-priced off the fitted $101.10). TP1 $114.00 (R1 **2.44**, p_be 29.1%), TP2 $118.00 (R2 3.37). Size 2 sh = $213.60, risk $5.90 = 0.08% of book. The 0.81-ATR stop sits under the 1.0-ATR noise floor, so the gate is **mandatory** — without it one normal ATR of overshoot turns −1R into −2R. Only name with a measured negative SPY correlation (ρ −0.392).
- **ZS — NO ACTION; re-arm level already moved up.** $306.71 (+0.76%) on a 0.02x bar. The $304.39 close reclaimed $300 but at **closeLoc 23.6% on 0.91x** — the $313.54 high was sold, not held → 3/3 no entry. Re-arm only on a completed close > **$313.64** (0.49 ATR away) on **≥1.2x** vol with **closeLoc ≥60%**; stop **$300.90** (0.90 ATR); hard invalidation below $300.90 = post-upthrust breakout dead. No stop/TP defined → no trade exists yet. ZS stays CRWD merger-arb; deal alert job 0bf6998c6d4d owns the arb levels.
- **AMZN — NO ACTION; monitor's dip plan is STALE.** Monitor prints "entry confirmation per approved plan" with dip $257.94–$252.48 (5% below spot) and TP $275.60 — the panel **retired that dip plan**. Real gate: close > **$275.60** on ≥1.3x vol, stop $266.50, R1 1.03 → **p_be 49.2%** (coin flip inside the 2.4% cost drag). ρ +0.761 = SPY beta. Shortening of thrust 2.25x→0.46x→0.62x into the 275.60 ceiling. 0 shares.
- **GEV — NO ACTION; unsizeable.** Best payoff on the board (R1 2.24, p_be 30.9%, stop 2.36 ATR) but 1 share = $803.76 vs the **$293.07** cap → **0 shares**. Gate $869.93 is 1.91 ATR away and both monitor entry levels ($907.24–$862.28) sit ABOVE spot. Do not lift the cap to reach it.
- **CRWV — NO ACTION.** $53.29, **R1 0.80 → p_be 55.6%** = structurally unprofitable at any win rate. Support at the 6m VPOC 52.42 tested from above and lost (closeLoc 95.5→12.6→15.5 on flat 0.71x). Re-arm only on close > $58.08 with closeLoc ≥67% and ≥1.0x; invalidation below $53.20.
- **ACMR — NO ACTION.** 🔴 WAIT confirmed: RSI_w 37.8, closeLoc 25.7%, below all SMAs, new 52-week low $34.97, no climax, no absorption, no trigger. Needs a green close > SMA20 $38.55 first.
- **GOOG — NO ACTION.** 3/3 NO TRADE: 3-bar fade 92→69→18 closeLoc, below SMA20 $277.65 and SMA50 $284.87; nearest trigger $292.66 is 1.75 ATR away; 6m VPOC $342.44 sits 23% above spot.
- **BCC — FLAGGED FALSE SIGNAL.** Dec-30's only 1.5x+ volume print (1.96x) arrived on a −0.92% close at **2.0% of range**, RSI_w 29.5 → a direction-blind volume gate confirming a seller. Break $54.08 is a short trigger, not a buy. Revisit only after a flush below 54.08 that recovers 54.80 on >1.5x volume.
- **RDDT — NO ACTION.** Highs stepping down 117.40→113.63→111.50→108.01; the 84.2% closeLoc rebound came on 0.98x — a bounce inside a downtrend. ρ +0.496 is a partial diversifier but the sequence kills the long case.
- **Rest of core — NO ACTION.** FBK RSI 26.9 / closeLoc 16.7% / 0.54x = oversold, no stopping volume; MRVL below SMA50 $165.58; MKSI plan retired (monitor 'STOP ZONE' stale); AMKR far below SMA50 $34.21; NVDA $135.92 below SMA50 $161.00; NVDU same 2× NVDA bet (ρ +0.943), levered decay; WTM 1 sh >> cap; OPEN $1.12 penny (job 8bde3f598c38).
- **Sleeve/watch (informational — job 6282d2f46c82 owns):** ON, DXPE, MTZ, GFS, MCHP, ADI, TXN, VLO, AVGO, ITRN. DXPE −4.17% and MCHP at 0.00x vol were down/quiet bars; sleeve state flat with no pending orders.
- **Regime gate: FAIL.** SPY closed $729.61 (−0.90%) — second consecutive close below SMA50 $736.67 and the 6m VAL $736.16; four-bar closeLoc 94.3→87.6→41.7→26.7 on rising volume 0.55/0.75/0.65/0.95 = participation rising into a decline, orderly distribution with no selling spike → no index spring to buy. Mean |ρ| 0.707 → **N_eff 1.39**; GDDY (ρ −0.392) is the only decoupler.

**Nearest trigger levels (each needs a completed close + volume confirmation):** GDDY $106.78 (+0.36 ATR, arm $106.80 on ≥1.2x & closeLoc ≥67%) · ZS $313.64 (+0.49 ATR on ≥1.2x & closeLoc ≥60%) · AMZN $275.60 (+0.67 ATR on ≥1.3x) · CRWV $58.08 (+0.89 ATR, R1 must re-derive — 0.80 today) · GOOG $292.66 (+1.75 ATR on ≥1.5x) · GEV $869.93 (+1.91 ATR, unsizeable) · ACMR reclaim > $39.63 on ≥1.5x.

**Sizing reality:** at the $293.07 cap every legal ticket is 1–2 shares → $5.90–$9.10 of risk = 0.08–0.12% of book, not 1%. The cap, not the stop, does the sizing at $7.3k equity. Scorecard 21/40 — below the 25 threshold: **no board arm; one gated order on GDDY.**

*FAST mode — monitor alerts + pending decisions only; no expert delegation. Next FULL 3-expert review at the next 04:30 ICT fire.*
