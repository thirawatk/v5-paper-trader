report = """# 📊 Daily Entry Report — Wed 09 Dec 2026 ICT

## 🔍 Full Scan Results
Scanned: 1,294 stocks | Candidates: 2 (score >= 7.0) | Market rows pulled: 2,456

| Ticker | Score | Price | %Δ | Setup reason |
|--------|------:|------:|:--:|--------------|
| AFG | 7.50 | $153.13 | -0.42% | PULLBACK · RSI 42.4 · Stoch 14.3 · Vol 0.64x · $12.7B |
| RLI | 7.25 | $66.21 | -0.53% | PULLBACK · RSI 43.4 · Stoch 16.6 · Vol 0.64x · CMF+ · $6.1B |

Both are specialty P&C insurers. **Two hits from one factor = one bet, not two.**

## ⚡ Intra-Day Watchlist Snapshot (informational)

| Ticker | Price | %Δ | RSI | Vol | SMA 20 | SMA 50 | SMA 100 | 5d | Verdict |
|--------|------:|:--:|---:|:--:|------:|------:|-------:|:--:|---------|
| GOOG | $280.06 | -1.38% | 51.4 | 0.74x | $282.32 | $306.13 | $324.00 | 4🔴/1🟢 | DOWNTREND |
| RDDT | $96.70 | +0.13% | 54.3 | 0.93x | $95.16 | $120.09 | $139.42 | 3🔴/2🟢 | BOUNCE |
| GDDY | $100.40 | -0.07% | 38.1 | 8.01x | $104.84 | $105.93 | $101.10 | 3🔴/2🟢 | DOWNTREND |
| ZS ⓗ | $287.36 | +4.93% | 77.1 | 0.62x | $231.21 | $225.72 | $200.28 | 2🔴/3🟢 | UPTREND |
| AMZN ⓗ | $259.43 | +1.63% | 50.9 | 0.71x | $258.83 | $256.18 | $256.16 | 3🔴/2🟢 | UPTREND |
| MRVL | $146.79 | +0.05% | 49.1 | 0.56x | $147.60 | $198.24 | $210.04 | 2🔴/3🟢 | DOWNTREND |
| GEV | $739.55 | +1.11% | 45.2 | 0.81x | $771.08 | $856.99 | $913.87 | 2🔴/3🟢 | DOWNTREND |
| ACMR | $39.47 | -0.59% | 43.2 | 0.70x | $44.51 | $53.38 | $65.29 | 4🔴/1🟢 | DOWNTREND |
| CRWV | $44.87 | -0.80% | 44.6 | 0.55x | $48.63 | $59.81 | $72.91 | 3🔴/2🟢 | DOWNTREND |
| WTM | $2115.19 | +1.78% | 26.9 | 1.12x | $2188.05 | $2172.24 | $2141.29 | 2🔴/3🟢 | DOWNTREND |
| ITRN | $50.68 | +2.16% | 62.1 | 0.68x | $47.64 | $49.95 | $51.42 | 2🔴/3🟢 | UPTREND |

ⓗ = already held → context only, never a new-entry candidate.

## 📍 Entry Verdicts & Levels (new entries only)

| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |
|--------|:-------:|--------|-----------|------|----|---------------|
| AFG | 🔴 NO BET | Pullback in uptrend, 12-bar distribution | $157.42–$157.91 (prior shelf) | $153.42 | $160.35 / $163.29 | 30 Nov = upthrust on 2.2x vol; volume drying into decline = no accumulation. Real trigger ($153.73) is only 0.39% above price → cap-bound, 2 sh |
| RLI | 🟡 WATCH | Distribution (Phase A→B) | $66.85 buy-stop (above 08 Dec high) | $65.65 | $70.62 / $72.16 | 30 Nov −6.1% gap down on 1.7x vol = SOW. 07 Dec bounce failed at $68.40. Only viable geometry, but buying into supply |

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents per ticker)

### AFG | Entry $153.73 | Stop $152.30 | TP1 $158.00 | TP2 $163.29 | R:R 2.99R | Trigger: NOT PRINTED
Price closed $153.13, below the $153.73 trigger. No SOS bar, no volume expansion (0.69x).

| Expert | Verdict | Conf | Action |
|--------|:-------:|:----:|--------|
| Thorp Edge | NO BET · 12/40 | High | Score fails badly. R:R geometry 1/5 — best case needs unfillable stop. Ex-div already passed → no catalyst |
| Wyckoff 2.0 | WAIT · Phase B→C | Med | 30 Nov upthrust (838k, widest rejection) + 01 Dec supply. 08 Dec = no-supply test (clv 0.58, 320k) but no spring, no LPS printed |
| Medallion | WATCH · 55% WR | Med | Effective N=1. 1,294→2 scarcity = threshold artifact, not information. Gate fired on a **low-volume DOWN bar** — direction-blind |

**Consensus AFG:** NO BET today. The scanner's PULLBACK flag contradicts the structure — this already distributed. Buy-stop at $157.42+ (prior shelf) breaks the notional cap; buy-stop at $153.73 is only 0.39% above price (nothing to trade) and yields 2 shares / $2.86 risk.

### RLI | Entry $66.85 | Stop $65.65 | TP1 $70.62 (3.14R) | TP2 $72.16 (4.43R) | R:R 3.14R | Trigger: NOT PRINTED
Price closed $66.21, below the $66.85 trigger. 08 Dec was a low-volume drift-down (−0.53%, 0.64x).

| Expert | Verdict | Conf | Action |
|--------|:-------:|:----:|--------|
| Thorp Edge | NO BET · 27/40 | Med | Closest of the day but under the 30 gate. Paying up after a high-volume gap = buying supply. R1 3.14 (p=24.1%) is genuinely good geometry |
| Wyckoff 2.0 | WAIT · Phase A→B | High | Effort 27:73 against (2.77M up-vol vs 7.34M down-vol). 25 Nov upthrust 1.77M shares. Price sitting ON VPOC $66.75 = no edge. Spring needed through $65.19 |
| Medallion | WATCH · 52–55% WR | Med | −6.1% event gap halves forward edge, fattens left tail. RSI 43 in a 2.7% ATR low-beta insurer = mostly noise. Volume gate is the one negative-tell-free factor |

**Consensus RLI:** 🟡 WATCH ONLY. Best geometry of the day (3.14R, breakeven 24.1%) but three independent reads land on "no trigger, buying into supply." Not an entry until $66.85 breaks with volume >1.0M.

## 🚨 Active Positions — informational only (owned by 906420a9f2e2)

| Ticker | Price | Entry | P&L | Regime | RSI | ATR | Monitor flag |
|--------|------:|------:|----:|--------|----:|----:|--------------|
| ZS | $287.36 | — | — | UPTREND | 77.1 | — | no exit signal |
| AMZN | $259.43 | — | — | UPTREND | 50.9 | — | no exit signal |

No recommendations here. Monitor reports 0 open positions and 0 exit signals — **pending 04:30 position review** for any holding decisions.

## 📈 Journey Snapshot

| Account | Capital | Deployed | Total | Today | Target |
|---------|--------:|---------:|------:|------:|--------|
| Journey (paper) | $9,702.01 | $464.19 (5/5) | $10,166.20 (+1.66%) | $0.00 | $100/day |

| Ticker | Entry→ | R | Days | Status |
|--------|-------:|--:|-----:|--------|
| ARKW | $154.06→$151.38 | -0.4R | 4 | 🔴 |
| HUBS | $240.51→$239.86 | -0.0R | 4 | 🔴 |
| ZM | $109.84→$106.30 | -0.5R | 4 | 🔴 |
| DXC | $14.98→$15.35 | +0.2R | 27 | 🟢 |
| BCO | $127.46→$125.35 | -0.3R | 2 | 🔴 |

Stats: 9 trades, W5/L4 (56%), total +1.76R, PF 1.46, max DD 1.7%. VIX 21.4.

## 📋 SUMMARY — All Entry Points

| Ticker | Side | Entry | Stop | TP1 | TP2 | R:R | Trigger State | Expert Consensus | Budget $2,500 |
|--------|:----:|------:|-----:|----:|----:|----:|:-------------:|------------------|--------|
| AFG | Long (if any) | $153.73 | $152.30 | $158.00 (2.99R) | $163.29 (6.69R) | 2.99R | ❌ NOT PRINTED | 3/3 NO BET / WATCH | 2 sh = $307 (82% cap) — cap-bound, $2.86 risk |
| RLI | Long (if any) | $66.85 | $65.65 | $70.62 (3.14R) | $72.16 (4.43R) | 3.14R | ❌ NOT PRINTED | 3/3 NO BET / WATCH | 5 sh = $334 (89% cap) — cap-bound, $6.00 risk |

## 🏁 Final Results (3-expert consensus on the day's best entry)

| Ticker | Best Call | Direction | Size | Entry | Stop | TP | R:R | Expert Consensus | Invalidation | Catalyst risk | Budget $2,500 |
|--------|-----------|:---------:|-----:|------:|-----:|---:|----:|------------------|--------------|---------------|--------|
| RLI | 🟡 WATCH — best geometry, no trigger | Long | 5 sh ($334.25) | $66.85 buy-stop | $65.65 | TP1 $70.62 / TP2 $72.16 | 3.14R / 4.43R (p=24.1% / 18.4%) | 0 BET, 3 WATCH/NO BET | Close < $64.59 (SMA50) | Q4 earnings Jan; ex-div just passed | $334 of $2,500 — **hold, do not arm** |
| AFG | 🔴 NO BET | Long (rejected) | 0 | — | — | — | — | 3 NO BET / WATCH | — | ex-div passed, no catalyst | $0 |

**No entry armed today.** Zero of the two candidates printed a trigger, and the two experts who did propose levels produced structurally broken geometry: RLI's Wyckoff trigger (TP1 $68.25 at $68.45 entry) computes to **−0.06R**, and AFG's compliant alternative computes TP1 to **0.99R (breakeven p=50.4%)** — both unprofitable regardless of win rate.

**Structural problem flagged (recurring):** at $66–$153 share prices the 15% notional cap ($375) binds before the 1% risk cap ($107) ever does. Every candidate today sizes to 2–5 shares and risks **$2.86–$6.00 — 0.03–0.06% of capital, not 1%**. Real risk per trade is ~15–35x smaller than intended. This is the same sizing conflict noted on MKSI/GEV — it needs a policy decision (either raise the per-name notional cap or accept that these are token positions).

**If either triggers tomorrow:** RLI needs a break of $66.85 on **>1.0M volume** (vs 509k today). A break on sub-average volume is a drift, not a trigger — skip it.
"""
with open('/root/.hermes/profiles/trader/scripts/daily_entry_report.md', 'w') as f:
    f.write(report)
print("written", len(report), "chars")
