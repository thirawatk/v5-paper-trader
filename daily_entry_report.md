# 📊 Daily Entry Report — Mon 28 Dec 2026 ICT

## 🔍 Full Scan Results
Scanned: 1,013 stocks (1,867 market rows / 1,463-ticker universe) | Candidates (score ≥7.0): **1**

| Ticker | Score | Price | %Δ | Setup reason |
|---|---|---|---|---|
| OSW | 8.0 | $30.34 | +0.26% | PULLBACK — above SMA50/100, below SMA20; Stoch 7.3; vol 0.28x |

**Filter outcome:** OSW clears liquidity ($3.0B mcap, ~900k avg vol). No other candidate emerged. Watchlist names (GOOG, RDDT, GDDY, NVDA, MRVL, GEV, ZS, BCC, FBK, ITRN, ACMR, AMKR, CRWV, OPEN) showed no 🟢 entry verdict today.

## ⚡ Intra-Day Watchlist Snapshot (informational)

| Ticker | Price | %Δ | RSI | Vol | SMA 20 | SMA 50 | SMA 100 | 5d | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| OSW | $30.34 | +0.26% | 44.4 | 0.28x | $31.68 | $29.95 | $26.99 | 2🔴/3🟢 | 🟡 WATCH |

## 📍 Entry Verdicts & Levels (new entries only)

| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |
|---|---|---|---|---|---|---|
| OSW | 🟡 WATCH — NO BET | PULLBACK (range low, above SMA50) | buy-stop $30.66 (above 12-24 high $30.64) | $28.54 (2.00 ATR) | $32.59 | Trigger NOT printed — 12-24 close 36% of range, vol 0.28x; needs SOS bar + volume expansion |

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents)

### OSW | Entry $30.66 | Stop $28.54 | TP1 $32.14 | TP2 $32.59 | R:R 0.83 / 1.25 | Trigger: NOT PRINTED — 12-24 close at 36.2% of range on 0.28x avg volume, no SOS bar

| Expert | Verdict | Conf | Action |
|---|---|---|---|
| thorp-edge-evaluation | **NO BET** — 21/40 (below 25 proceed bar) | High | Stand aside; fails edge-test vs SPY |
| wyckoff-2-0-trader | **NO TRADE** — no confirmed Wyckoff event (SC/AR/ST/spring/LPS/SOS absent) | High | Conditional long only on buy-stop $30.66 with volume expansion |
| medallion-pattern-recognition | **NO BET** — n=32, one name, t≈1.7, 20d cond mean < uncond | High | Statistics fail the t>3 bar |

**Key math (recomputed from approved levels):** entry $30.66, stop $28.54 (risk $2.12 = 2.36 ATR). TP1 $32.14 → R1 0.70, breakeven p = 1/(1+0.70) = **58.8%** — R1 < 1.0, structurally unprofitable. TP2 $32.59 → R2 0.91, breakeven p = **52.4%**. Scanner's "$30.34 entry / R2 1.25" used the last close as entry, not the required buy-stop, so both R multiples drop below 1.0 once the Wyckoff trigger price is applied.

**Base rate caveat:** OSW's own 2y history (n=32 matching bars) shows 5d hit 60.7%/+1.05% vs uncond 55.3%/+0.79%; 10d 72.0%/+2.20% vs 58.7%/+1.74%; 20d 80.0%/+2.38% vs **64.1%/+3.57%** — conditional mean underperforms unconditional at 20d. t≈1.7, single ticker, single regime → not deployable.

**Consensus:** NO ENTRY. Direction: neutral/skip. Invalidation: n/a (no position). Catalyst risk: no confirmed earnings date — unpriced gap risk. Do NOT market-buy the pullback; do NOT lower the stop to rescue the R multiple (fixes nothing — the binding constraint is the trigger price, not the stop).

## 🚨 Active Positions — informational only (owned by 906420a9f2e2)

| Ticker | Price | Entry | P&L | Regime | RSI | ATR | Monitor flag |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | No open paper-desk positions (book flat, cash $7,326.71) |

Monitor report shows **0 open positions, 0 exit signals**. Position decisions belong to 906420a9f2e2.

## 📈 Journey Snapshot

| Account | Capital | Deployed | Total | Today | Target |
|---|---|---|---|---|---|
| Journey (10-position sleeve) | $9,680.02 | $465.11 (5/5) | $10,145.13 | $0.00 | $100/day (1%) |

| Ticker | Entry→ | R | Days | Status |
|---|---|---|---|---|
| ARKW | $154.06→$151.38 | -0.4R | 4d | 🔴 |
| HUBS | $240.51→$239.86 | -0.0R | 4d | 🔴 |
| ZM | $109.84→$106.30 | -0.5R | 4d | 🔴 |
| BCO | $127.46→$130.87 | +0.5R | 15d | 🟢 |
| VSTS | $16.52→$16.73 | +0.1R | 10d | 🟢 |

Stats: W/L 5/5 (50% WR) | PF 1.38 | Total R +1.54 (+$145.12) | Max DD 1.7% | VIX 14.8

## 📋 SUMMARY — All Entry Points

| Ticker | Side | Entry | Stop | TP1 | TP2 | R:R | Trigger State | Expert Consensus | Budget $2,500 |
|---|---|---|---|---|---|---|---|---|---|
| OSW | Long (conditional) | $30.66 buy-stop | $28.54 | $32.14 | $32.59 | 0.70 / 0.91 | NOT PRINTED | 3/3 NO BET / NO TRADE | $0 deployed |

**No entries today.** OSW is a 🟡 WATCH: it fails the Thorp 21/40 bar, has no Wyckoff structure event, and its conditional base rates fail the Medallion t>3 bar. It becomes actionable only if a buy-stop above $30.66 fills on ≥1.5x volume expansion AND R1 recomputes ≥1.0 (i.e. trigger price stays below ~$30.80 with stop $28.54 → TP1 ≥ $32.14 gives R1 ≥ 1.0 at entry ≤ $30.90).

## 🏁 Final Results (3-expert consensus on the day's best entry)

| Ticker | Best Call | Direction | Size | Entry | Stop | TP | R:R | Expert Consensus | Invalidation | Catalyst risk | Budget $2,500 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OSW | NO BET | — | 0 shares | $30.66 buy-stop (not armed) | $28.54 | $32.14 / $32.59 | 0.70 / 0.91 | 3/3 NO BET or NO TRADE | Close < $30.09 (20d low) kills the structure | Unknown earnings date — unpriced gap | $0 |

**Bottom line:** scan produced one qualifying name, all three experts rejected it on measured expectancy (21/40, R1 < 1.0 at the required trigger price, t≈1.7 on n=32). Zero capital deployed today. Watch OSW for a volume-expanding SOS bar above $30.66; without it, stand aside.
