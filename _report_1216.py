#!/usr/bin/env python3
"""Render the 16 Dec 2026 Daily Entry Report (cron job 51604df99f62)."""

REPORT = """# 📊 Daily Entry Report — Wed 16 Dec 2026 ICT

## 🔍 Full Scan Results
Scanned: 1,338 stocks (universe 1,463; 2,506 market rows) | Candidates: 10 (score ≥ 7.0)

| Ticker | Score | Price | %Δ | Setup reason |
|---|---:|---:|---:|---|
| ENR | 8.00 | $25.80 | -2.86% | PULLBACK · RSI 44.9 · Stoch 12.4 · Vol 0.92x · 💰CMF+ · $1.8B |
| EPAM | 8.00 | $147.91 | -2.93% | PULLBACK · RSI 39.6 · Stoch 6.2 · Vol 1.02x · $7.5B |
| CHD | 7.75 | $109.64 | -0.39% | PULLBACK · RSI 45.0 · Stoch 17.2 · Vol 0.67x · 💰CMF+ · $25.9B |
| POOL | 7.75 | $202.59 | -2.28% | PULLBACK · RSI 41.3 · Stoch 9.7 · Vol 0.67x · 💰CMF+ · $7.2B |
| CAH | 7.50 | $263.89 | -0.43% | PULLBACK · RSI 44.0 · Stoch 13.1 · Vol 0.74x · $61.0B |
| RYAN | 7.50 | $45.46 | -1.11% | PULLBACK · RSI 40.8 · Stoch 10.7 · Vol 0.87x · $11.4B |
| EXR | 7.00 | $152.63 | -1.88% | PULLBACK · RSI 39.6 · Stoch 12.2 · Vol 1.42x · $31.9B |
| HAYW | 7.00 | $15.23 | -3.73% | PULLBACK · RSI 40.2 · Stoch 8.3 · Vol 0.90x · $3.2B |
| LLY | 7.00 | $1347.48 | -1.16% | PULLBACK · RSI 43.6 · Stoch 13.8 · Vol 0.79x · $1.27T |
| SIGI | 7.00 | $98.41 | -1.71% | PULLBACK · RSI 39.6 · Stoch 5.7 · Vol 0.95x · $5.8B |

**⚠️ Three structural defects in the scan output found before any expert ran:**

1. **All 10 scan levels are a formula.** Every scan stop is exactly 2.00 ATR and every TP2 exactly 2.50 ATR → identical R1 1.25 and breakeven p 44.4% on all ten names. Not a single structural level in the raw output.
2. **No candidate printed a trigger.** 9 of 10 closed RED (close < open); the sole green close was CAH at −0.43% vs prior close (+0.55 vs open, close-location 59.6% = mid-range, not upper third). Five closed in the bottom 5% of range: HAYW 1.4%, ENR 2.0%, SIGI 4.6%, POOL 5.1%, EPAM 5.2%.
3. **Measured correlation, not assumed.** 10-session returns to SPY: ENR 0.82, HAYW 0.66, EXR 0.47, RYAN 0.41, POOL 0.38, SIGI 0.23, LLY 0.22, EPAM 0.11, CHD −0.01, CAH −0.11. This is NOT one SPY-beta bet — but the insurer/bank corner (RYAN~LLY 0.83, RYAN~SIGI 0.70) collapses several arms. Experts measured N_eff between 1.9 and 5.7; mean ≈ 3–4 effective bets out of 10.

## ⚡ Intra-Day Watchlist Snapshot (informational)

| Ticker | Price | %Δ | RSI | Vol | SMA 20 | SMA 50 | SMA 100 | 5d | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GOOG | $258.92 | -1.57% | 38.0 | 0.81x | $276.77 | $298.86 | $320.57 | 5🔴/0🟢 | DOWNTREND |
| RDDT | $96.06 | +2.07% | 65.3 | 1.16x | $94.14 | $114.87 | $135.41 | 3🔴/2🟢 | BOUNCE |
| GDDY | $100.36 | -1.76% | 46.4 | 1.05x | $101.92 | $106.40 | $101.60 | 3🔴/2🟢 | DOWNTREND |
| NVDU | $33.59 | -7.16% | 19.8 | 0.78x | $49.87 | $90.73 | $113.75 | 3🔴/2🟢 | DOWNTREND |
| ZS ⓗ | $258.48 | +1.88% | 58.5 | 0.36x | $248.33 | $231.97 | $206.12 | 4🔴/1🟢 | UPTREND |
| BCC | $56.39 | -2.57% | 26.0 | 1.22x | $63.76 | $69.92 | $74.46 | 3🔴/2🟢 | DOWNTREND |
| FBK | $42.80 | -3.45% | 4.2 | 1.68x | $49.87 | $51.95 | $54.51 | 5🔴/0🟢 | DOWNTREND |
| AMZN ⓗ | $250.87 | -0.95% | 48.7 | 0.83x | $255.59 | $256.52 | $256.72 | 3🔴/2🟢 | DOWNTREND |
| MRVL | $149.16 | +1.12% | 62.8 | 0.68x | $145.34 | $186.35 | $207.31 | 2🔴/3🟢 | BOUNCE |
| GEV | $706.16 | +0.37% | 47.8 | 0.78x | $747.96 | $829.97 | $897.26 | 2🔴/3🟢 | DOWNTREND |
| MKSI | $192.22 | -1.46% | 50.5 | 0.88x | $200.43 | $212.16 | $243.54 | 3🔴/2🟢 | DOWNTREND |
| OPEN | $0.92 | +0.29% | 31.8 | 1.70x | $1.16 | $1.58 | $2.37 | 3🔴/2🟢 | DOWNTREND |
| ACMR | $36.10 | -0.69% | 40.4 | 0.58x | $41.80 | $49.16 | $62.77 | 3🔴/2🟢 | DOWNTREND |
| AMKR | $28.96 | -2.49% | 42.2 | 0.84x | $32.89 | $37.68 | $44.59 | 3🔴/2🟢 | DOWNTREND |
| CRWV | $41.24 | +4.27% | 47.9 | 0.89x | $45.80 | $55.29 | $71.15 | 3🔴/2🟢 | DOWNTREND |
| WTM | $1958.93 | -3.55% | 14.1 | 1.11x | $2133.20 | $2174.69 | $2133.61 | 5🔴/0🟢 | DOWNTREND |
| ITRN | $50.42 | -0.61% | 70.5 | 1.24x | $48.04 | $49.80 | $51.14 | 2🔴/3🟢 | UPTREND |
| NVDA | $119.22 | -3.56% | 20.2 | 0.88x | $141.90 | $180.24 | $199.58 | 3🔴/2🟢 | DOWNTREND |

ⓗ = already held → context only, never a new-entry candidate.
Monitor verdicts (from 04:30 position review): FBK/ACMR/CRWV all 🔴 WAIT. No exit signals. Book is FLAT.

## 📍 Entry Verdicts & Levels (new entries only)

| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |
|---|---|---|---|---|---|---|
| ENR | 🔴 NO BET | PULLBACK (failed) | $26.78 buy-stop | $25.78 | 1.73R VAH / 2.19R 20d high | 0.97 ATR stop · closed at low · 3/3 experts rejected |
| EPAM | 🔴 NO BET | TREND (markdown) | $153.16 buy-stop | $147.62 | 2.17R VPOC / 2.41R VAH | 0.94 ATR stop · at fresh 20d low · SOW bar, no SOS |
| CHD | 🔴 NO BET | RANGE (Phase B→C) | $110.98 buy-stop | $109.27 | 0.74R VPOC / 2.01R VAH | 0.81 ATR stop · vol 0.67x drying · no trigger |
| POOL | 🔴 NO BET | RANGE (Phase A distr.) | $207.78 buy-stop | $202.31 | 1.32R VPOC / 2.09R VAH | 0.77 ATR stop · at fresh 20d low · vol 0.67x |
| CAH | 🟡 WATCH | RANGE (Phase A–B) | $265.58 buy-stop | $261.39 | 1.29R / 1.56R SMA20 | Best Thorp score 23/40 (below gate) · only green close · 0.74 ATR stop |
| RYAN | 🔴 NO BET | TREND (markdown) | $46.20 buy-stop | $45.00 | 1.25R VPOC / 1.77R SMA20 | 0.73 ATR stop · 3rd consecutive lower appearance |
| EXR | 🟡 WATCH | RANGE (Phase B, upper edge) | $154.96 buy-stop | $152.22 | 1.78R VAH / 3.20R 20d high | Best Thorp score 28/40 — rejected on <1 ATR stop + distribution volume |
| HAYW | 🔴 NO BET | TREND (markdown, Phase D) | $15.94 buy-stop | $15.22 | 0.82R VPOC / 1.32R VAH | 1.24 ATR stop · R1 below 1.0 at VPOC · closed at low 1.4% |
| LLY | 🔴 NO BET | RANGE (Phase C/B) | $1371.00 buy-stop | $1341.49 | 0.75R VPOC / 2.29R VAH | 0.79 ATR stop · UNSIZABLE (1 sh = $1,371 > $293 cap) |
| SIGI | 🔴 NO BET | RANGE (Phase D→E failing) | $100.47 buy-stop | $98.31 | 1.03R VPOC / 2.05R VAH | 0.88 ATR stop · 3rd consecutive NO BET (22 → 19/40) |

**Trigger state for all 10: NOT PRINTED.** No green candle, no SOS bar, no volume expansion. Per Wyckoff stop-order discipline the correct action on an unconfirmed bar is no order.

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents per ticker)

### ENR | Entry $26.78 | Stop $25.78 | TP1 $28.51 (VAH, 1.73R) | TP2 $29.26 (2.19R) | R:R 1.73R | Trigger: NOT PRINTED — close $25.80 at 2.0% of range, 0.92x vol

| Expert | Verdict | Conf | Action |
|---|---|:---:|---|
| Thorp Edge | NO BET · 17/40 | High | Score fails badly. 0 validation, no backtest, capacity 2/5 — $107 risk = 107 sh = $2,865 vs $293 cap |
| Wyckoff 2.0 | WAIT · late Phase B / failed Phase D | Med | 12-15 SOW bar, closed at low on 1.5x vol. No Spring, no SOS. Invalidation close < $25.06 |
| Medallion | NOISE · 52–54% hit | Med | Gate FAILS (close at 2.0% of range, lower third). Base-rate edge <3σ. N_eff ≈ 5.7 (ENR ρ 0.82 = SPY proxy) |

**Consensus ENR:** NO BET. Knife-catch — closed at low, −10.9% in 11 sessions, no higher low, 0.97 ATR stop (one ATR of overshoot = −2R).

### EPAM | Entry $153.16 | Stop $147.62 | TP1 $159.28 (SMA20, 1.11R) | TP2 $165.18 (VPOC, 2.17R) | R:R 1.11R | Trigger: NOT PRINTED — close $147.91 at 5.2% of range, 1.02x vol

| Expert | Verdict | Conf | Action |
|---|---|:---:|---|
| Thorp Edge | NO BET · 19/40 | Med | Stop 0.94 ATR = noise-clip; at exact 20d low with no confirmation; 19 sh = $2,910 breaches $293 cap |
| Wyckoff 2.0 | NO TRADE · Phase D/E markdown | High | 12-04 UT/BC → 12-07 LPSY → 12-09 SOW → SOW extension. No Spring, no SOS. SOW bar not a trigger |
| Medallion | NOISE · n=51, 41% hit | High | 10-bar monotone slide to 20d low: 5/10/20d hit 41/41/47% vs 56-59% unconditional, t −1.32. Gate FAILS. N_eff 2.9 |

**Consensus EPAM:** NO BET. The clean 10-bar slide to an exact 20d low with volume steady is supply, not a base. Wait for a Spring against SMA50 $145.68 then an SOS.

### CHD | Entry $110.98 | Stop $109.27 | TP1 $114.42 (VAH, 2.01R) | TP2 $115.50 (1.99R) | R:R 2.01R | Trigger: NOT PRINTED — close $109.64 at 21.6% of range, 0.67x vol

| Expert | Verdict | Conf | Action |
|---|---|:---:|---|
| Thorp Edge | NO BET · 16/40 | High | Every achievable target sub-1R with a valid stop; scan R1 1.25 was a 2-ATR artifact. 62 sh = $6,880 = 23x cap |
| Wyckoff 2.0 | NO TRADE · Phase B→C | High | 12-10 wide-bar supply spike (3.47M), no result; 12-14 closing near low; 12-15 low-volume continuation. No SOS/Spring |
| Medallion | NOISE · t 2.03–2.79 | High | Measured 4 eras: 20d edge flips sign. Gate FAILS (0.67x vol + below-mid close). N_eff ≈ 1.9-5.7 |

**Consensus CHD:** NO BET. Lowest-beta name of the batch (SPY ρ −0.01) but a slow drift down with volume drying — no demand initiative.

### POOL | Entry $207.78 | Stop $202.31 | TP1 $213.67 (SMA20, 1.07R) | TP2 $219.23 (VAH, 2.09R) | R:R 1.07R | Trigger: NOT PRINTED — close $202.59 at 5.1% of range, 0.67x vol

| Expert | Verdict | Conf | Action |
|---|---|:---:|---|
| Thorp Edge | NO BET · 16/40 | High | 0.77 ATR stop not a stop; R1 1.07 to SMA20 barely clears; 19 sh = $3,948 = 13x cap |
| Wyckoff 2.0 | NO TRADE · Phase A distribution | Med | 12-04 $225.60 = failed UT; 12-10 1.77M on a down bar = supply event; lower highs 225.60→221.00→218.00. No Spring |
| Medallion | NOISE · POOL n=17, hit 50/56/44% | Med | Pooled n=214 looks strong but POOL alone is a coin flip; edge 2005-21 +2.6 to +4.6% vs 2021-26 +0.63%. Gate FAILS |

**Consensus POOL:** NO BET. At a fresh 20-day low with the 5d/10d/20d low all stacked at $202.31 — a single stop-hunt node, not support.

### CAH | Entry $265.58 | Stop $261.39 | TP1 $270.99 (1.29R) | TP2 $272.11 (SMA20, 1.56R) | R:R 1.29R | Trigger: NOT PRINTED — close $263.89, 59.6% of range, 0.74x vol (closed GREEN, the only one of 10)

| Expert | Verdict | Conf | Action |
|---|---|:---:|---|
| Thorp Edge | NO BET · 23/40 | Med | Best score of the day but below the 25 gate. 0.74 ATR stop under a triple-low cluster. 25 sh = $6,640 = 23x cap |
| Wyckoff 2.0 | WAIT · Phase A–B range-building | Med | 12-01 gap-down −6.2% on 4.02M = supply event; 12-15 = potential no-supply test at $261.39 but mid-range close on 0.74x. No SOS |
| Medallion | NOISE · n=13, t≈0.3 | Med | Gap-and-10-bar-base: 5/10/20d hit 53.8/46.2/61.5% vs 55-58% unconditional. Cross-market control MCK/COR/HSIC negative. Gate FAILS |

**Consensus CAH:** 🟡 WATCH ONLY. Highest Thorp score, only green close — but the stop is 0.74 ATR and the range midpoint $272.74 is 3% away. Re-arm on a close > $272.74 on >1.5x volume with a ≥1 ATR stop.

### RYAN | Entry $46.20 | Stop $45.00 | TP1 $47.70 (VPOC, 1.25R) | TP2 $48.32 (SMA20, 1.77R) | R:R 1.25R | Trigger: NOT PRINTED — close $45.46 at 38.2% of range, 0.87x vol

| Expert | Verdict | Conf | Action |
|---|---|:---:|---|
| Thorp Edge | NO BET · 21/40 | Med | Paper-only band. 1.25R to VPOC needs 44.4% win in a risk-off tape; stop is one bar wick. 88 sh = $4,066 = 14x cap |
| Wyckoff 2.0 | NO TRADE · Phase B markdown | High | 12-04 upthrust $51.09 → six lower highs/lows; 12-15 touched $45.00 but never undercut-and-reclaimed. No Spring, no SOS |
| Medallion | NOISE · prior-grade | Med | Gate FAILS (mid-range close 38.2%). 3 consecutive lower scans = widening loss, not base. N_eff ≈ 3.8 |

**Consensus RYAN:** NO BET. Third consecutive appearance, each lower (49.27 → 45.97 → 45.46). A declining candidate, not a basing one.

