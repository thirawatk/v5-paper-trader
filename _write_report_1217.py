from datetime import datetime

report = """# 📊 Daily Entry Report — Thu 17 Dec 2026 04:30 ICT

## 🔍 Full Scan Results
Scanned: 1,351 stocks (universe 1,463) | Candidates: 4 (score ≥7.0)

| Ticker | Score | Price | %Δ | Setup reason |
|--------|------:|------:|:--:|-------------|
| HAYW | 8.00 | $15.14 | -0.59% | PULLBACK, RSI 39.4, Stoch 2.1, vol 0.69x, CMF− |
| SIGI | 7.25 | $99.41 | +1.02% | PULLBACK, RSI 43.4, Stoch 10.5, vol 1.06x, CMF+ |
| AMPH | 7.00 | $28.03 | -2.23% | PULLBACK, RSI 43.7, Stoch 17.1, vol 0.80x, CMF− |
| IPAR | 7.00 | $129.52 | -1.52% | PULLBACK, RSI 41.0, Stoch 19.9, vol 1.57x, CMF+ |

Market context: SPY $696.15, RSI 36.1, below SMA20/50/EMA200, 6mo low $686.75 → risk-off tape.

## ⚡ Intra-Day Watchlist Snapshot (informational)
None — 4/4 scan candidates survived liquidity (>$500M mcap) but all failed 🟢 verdict on expert review; no watchlist names fired a new entry signal. (Watchlist rows in entry_monitor_report.md: 21 tickers, 4 entry verdicts, 0 exit signals — see Active Positions below.)

## 📍 Entry Verdicts & Levels (new entries only)

| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |
|--------|---------|--------|-----------|------|----|---------------|
| HAYW | 🔴 NO BET | DOWNTREND | — | — | — | No accumulation; 5 straight lower lows, CMF−, vol 0.76x |
| SIGI | 🔴 NO BET | DOWNTREND | — | — | — | Dead-cat bounce into 20d low; R1 0.54 |
| AMPH | 🔴 NO BET | DOWNTREND | — | — | — | SOW bar on 0.80x vol, sub-1-ATR stop; no trigger |
| IPAR | 🔴 NO BET | RANGE (dist.) | — | — | — | 5y base rate says continuation lower (36% hit) |

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents per ticker)

### HAYW | Entry $15.33 | Stop $15.02 | TP1 $16.41 | TP2 $16.58 | R:R 3.48/4.03 | Trigger: PRINTED — 12-16 whooped bar (close 39% range) — NOT a tradeable trigger
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (18/40) | high | No logical edge; only mean-reversion into a broken 20d low |
| Wyckoff | NOT TRADEABLE | high | Distribution range; 12-16 = SOW/continuation, no spring/SOS |
| Medallion | NOT TRADEABLE | high | Base rate 5d 21% win (near 20d low, RSI<45); n=2 in-sample — no stat edge |

Consensus: STAY OUT — stop below candle low = 0.54 ATR (noise stop); no seller absorbed. | Budget $2,500

### SIGI | Entry $99.96 | Stop $94.55 | TP1 $102.90 | TP2 $105.48 | R:R 0.54/1.02 | Trigger: NOT PRINTED — 12-16 wide bar (2.24) closed 75.7% — spring candidate only, no confirmation bar
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (17/40) | high | R1 0.54 → breakeven 65% win rate; unverifiable scan R1 |
| Wyckoff | NOT TRADEABLE | high | Phase A→B transition; 97.71 spring untested; no SOS |
| Medallion | NOT TRADEABLE | high | Pattern n=4, t=1.33; SPY-relative 5d flips negative |

Consensus: STAY OUT — SPRING CANDIDATE, needs reclaim of $99.96 on >1.5x vol, then buy-stop. | Budget $2,500

### AMPH | Entry $28.55 | Stop $27.65 | TP1 $29.31 | TP2 $30.66 | R:R 0.84/2.34 | Trigger: NOT PRINTED — 12-16 closed 39.5% of range on 0.80x vol
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (19/40) | high | No edge; stop 0.86 ATR inside daily noise |
| Wyckoff | NOT TRADEABLE | high | SOW bar, no initiative volume; price on SMA50 27.97 + 20d low |
| Medallion | NOT TRADEABLE | high | 3y base rate: low-vol close-low bars 41–47% win (t −1.3 to −1.8); 10+ ≥7% gap days in 3y |

Consensus: STAY OUT — earnings gap risk on $1.2B generic pharma; no trigger. | Budget $2,500

### IPAR | Entry $130.77 | Stop $125.20 | TP1 $138.00 | TP2 $141.65 | R:R 1.30/1.95 | Trigger: NOT PRINTED — 12-16 shakeout (vol 1.57x, close 77.4%) is a spring candidate, NOT an SOS
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (16/40) | high | 16/40 — lowest of the day; round-trip cost eats the 1R |
| Wyckoff | NOT TRADEABLE | high | Phase C shakeout below 125.41; needs confirmation bar reclaiming $133.36 |
| Medallion | NOT TRADEABLE | high | 5y pattern: 5d −0.96% / 36% hit (n=14); 10d −2.90% / 36% — continuation, not reversal |

Consensus: STAY OUT — wait for reclaim of $133.36 (VAL), then buy-stop above confirmation bar high. | Budget $2,500

## 🚨 Active Positions — informational only (owned by 906420a9f2e2)
| Ticker | Price | Entry | P&L | Regime | RSI | ATR | Monitor flag |
|--------|------:|------:|-----|--------|-----|-----|--------------|
| — | — | — | — | — | — | — | Monitor reports **0 open positions** (paper desk flat, cash $7,326.71 per 23 Nov ruling) |

No exit flags. No recommendations here — position actions belong to 906420a9f2e2.

## 📈 Journey Snapshot
| Account | Capital | Deployed | Total | Today | Target |
|---------|--------:|---------:|------:|------:|-------:|
| Journey | $9,680.02 | $465.11 (5/5) | $10,145.13 🟢 +1.45% | $0.00 (0.00%) | $100/day (1%) |

| Ticker | Entry→ | R | Days | Status |
|--------|--------|----|-----:|--------|
| ARKW | $154.06→$151.38 | -0.4R | 4 | open |
| HUBS | $240.51→$239.86 | -0.0R | 4 | open |
| ZM | $109.84→$106.30 | -0.5R | 4 | open |
| BCO | $127.46→$123.72 | -0.5R | 8 | open |
| VSTS | $16.52→$15.89 | -0.4R | 3 | open |

Stats: 10 trades · W:5 L:5 · WR 50% · PF 1.38 · Max DD 1.7% · Total R +1.54 · Total P&L +$145.12

## 📋 SUMMARY — All Entry Points
| Ticker | Side | Entry | Stop | TP1 | TP2 | R:R | Trigger State | Expert Consensus | Budget $2,500 |
|--------|------|------:|-----:|----:|----:|----:|---------------|------------------|--------------|
| HAYW | long | — | — | — | — | — | Not printed (0.54 ATR noise stop) | 3/3 NO BET | $0 |
| SIGI | long | — | — | — | — | — | Not printed (spring unconfirmed) | 3/3 NO BET | $0 |
| AMPH | long | — | — | — | — | — | Not printed (SOW, 0.80x vol) | 3/3 NO BET | $0 |
| IPAR | long | — | — | — | — | — | Not printed (spring unconfirmed) | 3/3 NO BET | $0 |

**Budget: $0 deployed of $2,500 — zero qualifying entries today.**

## 🏁 Final Results (3-expert consensus on the day's best entry)
| Ticker | Best Call | Direction | Size | Entry | Stop | TP | R:R | Expert Consensus | Invalidation | Catalyst risk | Budget $2,500 |
|--------|-----------|-----------|------|------:|-----:|----:|----:|------------------|--------------|---------------|--------------|
| IPAR | WATCH — spring candidate, no entry | long | 0 | — | $125.20 | $138.00 / $141.65 | 1.30 / 1.95 | 3/3 NO BET (16/40) | close < $125.41 | earnings ~Feb, ATR 3.35% | $0 |

**Best call of the day = STAY IN CASH.** No candidate cleared the 25/40 Thorp bar (highest 19/40, AMPH). Two spring candidates (SIGI, IPAR) worth re-scanning: SIGI needs a reclaim of $99.96 on >1.5x vol; IPAR needs a reclaim of $133.36 to confirm the shakeout. Do NOT chase; all four are pullbacks into a risk-off tape (SPY RSI 36, below all MAs).

_Paper trading only. No new-entry instructions were issued._
"""

with open("/root/.hermes/profiles/trader/scripts/daily_entry_report.md", "w") as f:
    f.write(report)
print("WROTE", len(report), "chars")
