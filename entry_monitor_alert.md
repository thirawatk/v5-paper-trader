# 📡 Entry Monitor — Thu 31 Dec 2026 22:30 ICT (intraday)

**Mode: FAST** · Book: **FLAT** (0 positions) · cash **$7,326.71** · 1% risk unit **$73.27** · 4% single-name cap **$293.07** · last completed session = **Wed 30 Dec 2026**

Authority for every level below = **31 Dec 04:30 FULL 3-expert review**. This fire records tape drift only — every core name prints vol ≤0.16x (pre-NYE holiday tape), so no gate is reachable on an incomplete bar.

## Summary table

| Ticker | Price | Δ% | RSI | Vol | Verdict | Entry / Trigger | Stop | TP | Status |
|---|---:|---:|---:|---:|---|---|---:|---:|---|
| GOOG | — | — | — | — | NO TRADE | close > $292.66 on ≥1.5x, closeLoc ≥67% | — | — | not re-scanned this fire (quiet tape) |
| RDDT | — | — | — | — | NO TRADE | — | — | — | not re-scanned this fire (quiet tape) |
| GDDY | $105.09 | -0.37% | 61.6 | 0.02x | **ARMED (gated)** ⏳ MONITOR | close > **$106.78** on **≥1.2x** vol AND **closeLoc ≥67%** → buy-stop $106.80 | **$103.85** (0.81 ATR) | $114 (R1 2.44, p_be 29.1%) / $118 (R2 3.37) | $1.69 / 0.46 ATR below gate on 0.02x → **no action**; 2 sh, risk $5.90 |
| NVDU | — | — | — | — | NO TRADE | — | — | — | not re-scanned this fire (quiet tape) |
| ZS | — | — | — | — | NO TRADE (re-arm gated) | close > $313.64 on ≥1.2x, closeLoc ≥60% | $300.90 | — | not re-scanned this fire (quiet tape) |
| BCC | — | — | — | — | **FLAGGED FALSE SIGNAL** | short trigger < $54.08 (not a buy) | — | — | not re-scanned this fire (quiet tape) |
| FBK | — | — | — | — | NO TRADE | — | — | — | not re-scanned this fire (quiet tape) |
| AMZN | $269.54 | -0.85% | 78.1 | 0.11x | ⚠️ **NO TRADE** (monitor prints 🟢 UPTREND) | real gate close > $275.60 on ≥1.3x vol | $266.50 | $285 (R1 1.03, p_be 49.2%) / $290 | R1 = coin flip; monitor dip plan $257.94–$252.48 **STALE/retired**; 0.95 ATR to gate |
| MRVL | — | — | — | — | NO TRADE | — | — | — | not re-scanned this fire (quiet tape) |
| GEV | $794.78 | -1.52% | 74.8 | 0.08x | **NO TRADE** — ⚠️ BOUNCE (downgraded from UPTREND) | gate $869.93 | $790.73 | $1052.78 (R1 2.24, p_be 30.9%) | 1 sh = $795 > $293 cap → **0 size**; monitor entry $794.92 now BELOW spot |
| MKSI | — | — | — | — | NO TRADE | plan RETIRED | — | — | not re-scanned this fire (quiet tape) |
| OPEN | — | — | — | — | penny (separate job) | break ≤$1.09 / reclaim ≥$1.44 | — | — | job 8bde3f598c38 owns it |
| ACMR | $34.69 | -1.89% | 40.7 | 0.11x | 🔴 WAIT | green close > SMA20 $38.51 | — | — | Stoch 2.6, knife — no market-buy; no climax/absorption |
| AMKR | — | — | — | — | NO TRADE | — | — | — | not re-scanned this fire (quiet tape) |
| CRWV | $52.15 | -3.11% | 61.8 | 0.16x | **NO TRADE (R1 fatal)** | re-arm > $58.08 closeLoc ≥67% ≥1.0x | $53.20 (1.02 ATR) | $62.00 (R1 **0.80**, p_be 55.6%) | R1 < 1.0 = structurally unprofitable; monitor's $50.74 dip entry overridden |
| WTM | — | — | — | — | untradeable | — | — | — | not re-scanned this fire (quiet tape) |
| ITRN | — | — | — | — | sleeve (info) | job 6282d2f46c82 | — | — | sleeve owns |
| NVDA | — | — | — | — | NO TRADE | — | — | — | not re-scanned this fire (quiet tape) |
| ON / DXPE / MTZ / GFS / MCHP / ADI / TXN / VLO / AVGO | — | — | — | — | sleeve (info) | job 6282d2f46c82 | — | — | sleeve owns |

**No exit signals — nothing is held.** `POSITIONS = {}` in `monitor_entries.py`; sleeve state `v5_paper_state_x.json` reports `positions: []`, `pending: []`. Sleeve names are informational only — job 6282d2f46c82 owns their entries and exits.

---

## Monitor alerts (verbatim, 22:30 ICT)

```
**📡 Entry Monitor — Thu 31 Dec 2026 22:30 ICT**

📡 **GDDY Entry Monitor**
Price: $105.09 (-0.37%) | RSI: 61.6 | Vol: 0.02x
SMA 20: $102.18 | SMA 50: $106.34 | SMA 100: $102.68
5d: 2🔴/3🟢
• 📏 Testing SMA 50 support at $106.34

📍 **VERDICT: ⏳ MONITOR** | Regime: BOUNCE

📡 **AMZN Entry Monitor**
Price: $269.54 (-0.85%) | RSI: 78.1 | Vol: 0.11x
SMA 20: $262.27 | SMA 50: $258.89 | SMA 100: $257.71
5d: 4🔴/1🟢
• 📈 MACD hist turned positive (1.20) — entry confirmation per approved plan

📍 **VERDICT: 🟢 UPTREND** | Entry on dip: $257.94–$252.48 | Stop: $241.74 | TP: $275.6

📡 **GEV Entry Monitor**
Price: $794.78 (-1.52%) | RSI: 74.8 | Vol: 0.08x
SMA 20: $774.62 | SMA 50: $794.92 | SMA 100: $877.56
5d: 4🔴/1🟢
• 📏 Testing SMA 50 support at $794.92 — stronger entry

📍 **VERDICT: ⚠️ BOUNCE** | Risky | Wait for SMA50 reclaim (>$794.92) | Entry then: $794.92

📡 **ACMR Entry Monitor**
Price: $34.69 (-1.89%) | RSI: 40.7 | Stoch: 2.6 | Vol: 0.11x
SMA 20: $38.51 | SMA 50: $43.33 | SMA 100: $58.34
5d: 4🔴/1🟢
• 📏 At/near 78.6% retrace $45.57 — deep support, no entry without reversal trigger

📍 **VERDICT: 🔴 WAIT** | DOWNTREND below all SMAs | Needs green close > SMA20 $38.51 | Knife — no market-buy

📡 **CRWV Entry Monitor**
Price: $52.15 (-3.11%) | RSI: 61.8 | Stoch: 60.8 | Vol: 0.16x
SMA 20: $49.97 | SMA 50: $50.74 | SMA 100: $68.33
5d: 3🔴/2🟢
• 📏 Testing SMA50 support $50.74 — stronger entry

📍 **VERDICT: 🟢 UPTREND** | Entry on dip: $50.74 (SMA50) | Stop: $44.25 | TP1: $58.72 TP2: $65.3
```

---

## Pending decisions (FAST — authority = 31 Dec 04:30 FULL 3-expert review)

**Position lines: NONE.** Book is FLAT — every verdict above is an entry observation, not an exit flag.

- **GDDY — NO ACTION; the only armed order on the board.** $105.09 (−0.37%), **0.46 ATR / $1.69 below the $106.78 gate on a 0.02x bar** = no participation, not a breakout. Experts arm a buy-stop **$106.80** only on a completed close > $106.78 with **vol ≥1.2x AND closeLoc ≥67%**. Stop **$103.85** (top of the rising shelf). TP1 $114.00 (R1 **2.44**, p_be 29.1%), TP2 $118.00 (R2 3.37). Size 2 sh = $210.18, risk $5.90 = 0.08% of book. Only name with a measured negative SPY correlation (ρ −0.392).
- **ZS — NO ACTION; re-arm level unchanged.** Re-arm only on a completed close > **$313.64** on **≥1.2x** vol with **closeLoc ≥60%**; stop **$300.90**. Hard invalidation below $300.90 = post-upthrust breakout dead. ZS stays CRWD merger-arb; deal alert job 0bf6998c6d4d owns the arb levels.
- **AMZN — NO ACTION; monitor's dip plan is STALE.** Monitor prints "entry confirmation per approved plan" with dip $257.94–$252.48 (4.5% below spot) and TP $275.60 — the panel **retired that dip plan**. Real gate: close > **$275.60** on ≥1.3x vol, stop $266.50, R1 1.03 → **p_be 49.2%** (coin flip inside the 2.4% cost drag). ρ +0.761 = SPY beta. RSI 78.1 extended. 0 shares.
- **GEV — NO ACTION; unsizeable, and the monitor just downgraded it.** ⚠️ BOUNCE replaces 🟢 UPTREND this fire (was UPTREND at 21:30). Best payoff on the board (R1 2.24, p_be 30.9%, stop 2.36 ATR) but 1 share = $794.78 vs the **$293.07** cap → **0 shares**. Gate $869.93 is ~2.2 ATR away and the monitor's own entry level ($794.92) now sits ABOVE spot. Do not lift the cap to reach it.
- **CRWV — NO ACTION; monitor's 🟢 UPTREND overridden.** $52.15 (−3.11%), **R1 0.80 → p_be 55.6%** = structurally unprofitable at any win rate. The monitor's dip entry ($50.74) / stop ($44.25) / TP1 ($58.72) with the panel's numbers is a 0.80 R trade. Support at the 6m VPOC 52.42 was tested from above and lost. Re-arm only on close > $58.08 with closeLoc ≥67% and ≥1.0x; invalidation below $53.20.
- **ACMR — NO ACTION.** 🔴 WAIT confirmed: below all SMAs, Stoch 2.6, new lows, no climax, no absorption, no trigger. Needs a green close > SMA20 $38.51 first.
- **Regime gate: FAIL.** SPY closed $729.61 (−0.90%) — second consecutive close below SMA50 $736.67 and the 6m VAL $736.16; participation rising into the decline, orderly distribution with no selling spike → no index spring to buy. Mean |ρ| 0.707 → **N_eff 1.39**; GDDY (ρ −0.392) is the only decoupler.
- **Rest of core — NO ACTION** (carried from the 04:30 review, not re-scanned on this quiet tape): GOOG below SMA20/SMA50, trigger $292.66 1.75 ATR away; RDDT highs stepping down 117.40→108.01; BCC flagged false signal (1.96x bar closed at 2.0% of range = seller, not spring; $54.08 is a short trigger); FBK RSI 27.9, no stopping volume; MRVL below SMA50 $165.58; MKSI plan retired (monitor 'STOP ZONE' stale); AMKR below SMA50 $34.21; NVDA below SMA50 $161.00; NVDU same 2× NVDA bet (ρ +0.943); WTM 1 sh >> cap; OPEN $1.12 penny (job 8bde3f598c38).
- **Sleeve/watch (informational — job 6282d2f46c82 owns):** ON, DXPE, MTZ, GFS, MCHP, ADI, TXN, VLO, AVGO, ITRN. Sleeve state flat with no pending orders.

**Nearest trigger levels (each needs a completed close + volume confirmation):** GDDY $106.78 (+0.46 ATR, arm $106.80 on ≥1.2x & closeLoc ≥67%) · ZS $313.64 (+0.49 ATR on ≥1.2x & closeLoc ≥60%) · AMZN $275.60 (+0.95 ATR on ≥1.3x) · CRWV $58.08 (R1 must re-derive — 0.80 today) · GOOG $292.66 (+1.75 ATR on ≥1.5x) · GEV $869.93 (unsizeable) · ACMR reclaim > $38.51 green close.

**Sizing reality:** at the $293.07 cap every legal ticket is 1–2 shares → $5.90–$9.10 of risk = 0.08–0.12% of book, not 1%. The cap, not the stop, does the sizing at $7.3k equity. Scorecard 21/40 — below the 25 threshold: **no board arm; one gated order on GDDY.**

*FAST mode — monitor alerts + pending decisions only; no expert delegation. Next FULL 3-expert review at the next 04:30 ICT fire.*
