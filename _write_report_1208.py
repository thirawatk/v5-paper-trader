report = """# 📊 Daily Entry Report — Tue 08 Dec 2026 ICT

## 🔍 Full Scan Results
Scanned: 1,309 stocks (2,454 rows pulled) | Candidates: **1** (score ≥ 7.0)

| Ticker | Score | Price | %Δ | Setup reason |
|--------|------:|------:|----:|--------------|
| ASO | 7.0 | $62.03 | -6.63% | PULLBACK — RSI 39.9, Stoch 5.0, vol 2.0x; 6th straight lower close into SMA50 $61.95 |

**Scan stats:** Universe file 1,463 tickers; 1,309 actually priced; only ASO cleared the 7.0 composite bar. Weakest scan in weeks — 14 of 15 watchlist names are still in DOWNTREND regime.

## ⚡ Intra-Day Watchlist Snapshot (informational)
| Ticker | Price | %Δ | RSI | Vol | SMA 20 | SMA 50 | SMA 100 | 5d | Verdict |
|--------|------:|----:|----:|----:|-------:|-------:|--------:|:--:|---------|
| GOOG | $283.98 | +0.79% | 51.6 | 0.70x | $282.62 | $307.31 | $324.66 | 3🔴/2🟢 | ⏳ MONITOR — regime BOUNCE, entry unclear |
| RDDT | $96.57 | -0.84% | 56.8 | 1.10x | $95.37 | $121.02 | $140.26 | 3🔴/2🟢 | ⏳ MONITOR |
| GDDY | $100.47 | -0.15% | 31.6 | 1.11x | $105.41 | $105.80 | $101.04 | 3🔴/2🟢 | ⏳ MONITOR |
| BCC | $62.89 | -2.09% | 38.6 | 1.03x | $66.36 | $71.71 | $75.43 | 4🔴/1🟢 | 🔴 WAIT |
| FBK | $48.40 | -2.20% | 19.1 | 1.24x | $52.47 | $52.70 | $55.30 | 5🔴/0🟢 | 🔴 WAIT — oversold, no base |
| MRVL | $146.71 | -3.42% | 50.6 | 0.78x | $147.99 | $200.34 | $210.46 | 2🔴/3🟢 | 🔴 WAIT |
| GEV | $731.42 | -6.85% | 46.3 | 1.06x | $775.57 | $861.20 | $917.05 | 2🔴/3🟢 | 🔴 WAIT — untradeable size |
| MKSI | $201.57 | -3.47% | 49.0 | 0.58x | $206.12 | $220.99 | $251.89 | 2🔴/3🟢 | 🔴 WAIT |
| ACMR | $39.70 | -4.61% | 43.7 | 1.02x | $45.02 | $54.11 | $65.73 | 3🔴/2🟢 | 🔴 WAIT — knife |
| CRWV | $45.23 | -5.65% | 45.0 | 0.82x | $48.84 | $60.62 | $73.19 | 2🔴/3🟢 | 🔴 WAIT — knife |
| AMKR | $31.63 | -5.04% | 45.6 | 0.88x | $34.50 | $40.49 | $46.66 | 3🔴/2🟢 | 🔴 WAIT |
| ITRN | $49.61 | -0.96% | 60.5 | 0.67x | $47.70 | $49.97 | $51.47 | 2🔴/3🟢 | ⏳ MONITOR |
| NVDU | $40.87 | -11.55% | 35.8 | 0.65x | $61.16 | $104.12 | $118.99 | 4🔴/1🟢 | 🔴 WAIT — 2x levered, bleeding |
| OPEN | $1.08 | -2.70% | 47.4 | 0.98x | $1.24 | $1.74 | $2.56 | 4🔴/1🟢 | 🔴 WAIT — sub-$1.09 break alert live |
| NVDA | $130.87 | -5.72% | 39.4 | 0.84x | $154.29 | $192.83 | $204.40 | 4🔴/1🟢 | 🔴 WAIT — below all SMAs |
| MNST | $45.19 | +0.09% | 46.2 | 0.95x | $44.18 | $44.72 | $45.38 | 0🔴/5🟢 | ⏳ MONITOR — only green 5d in book |
| ZS | $273.85 | -7.78% | 73.0 | 0.66x | $226.79 | $223.96 | $198.90 | 3🔴/2🟢 | ℹ️ HELD — no new entry |
| AMZN | $255.26 | +0.29% | 48.4 | 0.64x | $259.21 | $255.91 | $256.04 | 3🔴/2🟢 | ℹ️ FLAT since 20 Nov stop |

## 📍 Entry Verdicts & Levels (new entries only)
| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |
|--------|---------|--------|-----------:|-----:|---:|---------------|
| ASO | 🔴 **NO ENTRY TODAY** | Uptrend pullback → distribution | n/a — defer post-earnings | $58.86 (ATR) / $56.65 (scan) | $68.75 | **Earnings TODAY 08:00 ET, EPS est $1.06.** Pre-earnings buy-stop is not operable. |

**Why no entry:** the scan's own geometry is unprofitable before any earnings consideration — trigger $66.27 → TP2 $68.75 = **0.26R**, breakeven probability **79.5%** against a measured 48.4% hit rate. Then multiply by an earnings gap that has moved this name ±3% or more on 10 of 11 prints.

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents per ticker)

### ASO | Entry $66.37 (post-gap ST) | Stop $58.86 | TP1 $68.75 | TP2 $73.00 | R:R 0.34 / 0.94 | Trigger: **NOT PRINTED** — 12-07 was a wide-range down bar closing at 16% of range on 2.0x volume. No AR, no ST, no spring.

| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp Edge (/40) | **NO BET — 27/40** | High | Reject on payoff: R1 0.26 needs 79.5% win vs 48.4% observed. Edge is *negative* vs unconditional base rate at 5d. |
| Wyckoff 2.0 | **WAIT** | High | Distribution completing: upthrust at $73.88 on 0.52M vol → 11-30 wide break on 2.47M → 6 lower closes. 12-07 = selling-climax *candidate* only. No ST = no trade. |
| Medallion | **NOISE / INSUFFICIENT** | High | t-stats 0.15 / 0.68 / 0.94 at 5/10/20d. n_eff ≈ 10 (10 of 32 signals in Mar–Apr 2025 alone). Cannot approach t>3.0. |
| Cross-check (web) | **VERIFIED + WARNING** | — | NASDAQ, liquid, Q3 print confirmed Dec 8 pre-open. Stephens + Monness downgrades into the print (Dec 1). Short interest 19.5% of float = gap amplifier. |

**Consensus: NO BET — 3 of 3 experts negative, fact-check adds a downgrade catalyst. Direction: none. Size: 0. Budget used: $0 of $2,500.**

**If Tay still wants exposure post-print — the only defensible plan:** wait for gap resolution + 2 bars. If the selling-climax low $61.45 holds on lighter volume, buy-stop above the ST candle high, stop below the ST candle low, **max 15 shares** (gap risk still decaying), TP1 $66.02, TP2 $69.48. Invalidation: close below $61.45 → next node $54.90 (SMA100/EMA200).

**Do-NOT:** do not arm a pre-earnings buy-stop; do not market-buy; do not carry 25 shares through a ±9% gap on a $107 risk budget (−9% = −$140, 1.3× full risk).

## 🚨 Active Positions — informational only (owned by 906420a9f2e2)
| Ticker | Price | Entry | P&L | Regime | RSI | ATR | Monitor flag |
|--------|------:|------:|----:|--------|----:|----:|--------------|
| ZS | $273.85 | n/a (claim) | — | UPTREND | 73.0 | — | -7.78% today; monitor shows 0 exit signals |
| AMZN | $255.26 | flat | — | DOWNTREND | 48.4 | — | Stopped 20 Nov @ $253.44, life −$22.69 |
| OPEN | $1.08 | unknown | — | DOWNTREND | 47.4 | — | $1.09 break alert live — below level now |

**No recommendations here.** Exit signals: 0. Any position action belongs to the 04:30 position review.

## 📈 Journey Snapshot
| Account | Capital | Deployed | Total | Today | Target |
|---------|--------:|---------:|------:|------:|-------:|
| Trading Journey | $9,702.01 | $464.19 (5/5) | $10,166.20 🟢 +1.66% | $0.00 | $100/day (1%) |

| Ticker | Entry→ | R | Days | Status |
|--------|-------:|---:|-----:|--------|
| ARKW | $154.06→$151.38 | -0.4 | 4 | 🔴 |
| HUBS | $240.51→$239.86 | -0.0 | 4 | 🔴 |
| ZM | $109.84→$106.30 | -0.5 | 4 | 🔴 |
| DXC | $14.98→$15.42 | +0.2 | 26 | 🟢 |
| BCO | $127.46→$128.30 | +0.1 | 1 | 🟢 |

**Stats:** W5/L4 (56%) | PF 1.46 | Max DD 1.7% | Total R +1.76 (avg +0.20R) | P&L +$166.19 | VIX 23.5

**Long-term:** VOO $662.89 (-0.97%), RSI 42.5, **-7.7% from 52w high, below SMA100 $696.17** → DCA trigger active (2 signals). VIX 23.5 = elevated, good for adding.

## 📋 SUMMARY — All Entry Points
| Ticker | Side | Entry | Stop | TP1 | TP2 | R:R | Trigger State | Expert Consensus | Budget $2,500 |
|--------|------|------:|-----:|----:|----:|-----|---------------|------------------|---------------|
| ASO | Long (deferred) | $66.37 | $58.86 | $68.75 | $73.00 | 0.34 / 0.94 | ❌ NOT PRINTED — earnings gap today | 🔴 3/3 NO BET | $0 used |

## 🏁 Final Results (3-expert consensus on the day's best entry)
| Ticker | Best Call | Direction | Size | Entry | Stop | TP | R:R | Expert Consensus | Invalidation | Catalyst risk | Budget $2,500 |
|--------|-----------|-----------|-----:|------:|-----:|---:|-----|------------------|--------------|---------------|---------------|
| ASO | **STAND DOWN** — no new entry | n/a | 0 sh | — | — | — | <1.0 | 🔴 3/3 NO BET (Thorp 27/40, Wyckoff WAIT, Medallion NOISE) | n/a | **Q3 earnings 08:00 ET today**; 2 downgrades into print; 19.5% short float | $0 / $2,500 |

**Bottom line:** zero qualifying new entries. The one candidate fails Thorp's payoff test (0.26R, p=79.5%), fails Wyckoff structure (no ST after a selling climax), and fails Medallion significance (t<1, n_eff≈10) — and it reports earnings in three hours. Cash is a position. The only live action item is the **VOO DCA window** (-7.7% from high, below SMA100) for the long-term book.
"""
with open('/root/.hermes/profiles/trader/scripts/daily_entry_report.md', 'w') as f:
    f.write(report)
print('written', len(report), 'chars')
