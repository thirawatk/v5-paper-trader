"""Build the daily entry report — 15 Dec 2026.

All numbers sourced from _bars_1215.json (6mo Wilder-seeded) and the 21 expert verdicts.
Verdict column is from the 3-expert panel; no candidate cleared the >=25/40 Thorp bar.
"""

REPORT = """# 📊 Daily Entry Report — Tue 15 Dec 2026 ICT

## 🔍 Full Scan Results
Scanned: 1,322 stocks (universe 1,463, 2,478 market rows pulled) | Candidates: 7 (score ≥ 7.0)

| Ticker | Score | Price | %Δ | Setup reason |
|--------|------:|------:|----:|--------------|
| KIM | 7.5 | $24.86 | -0.20% | PULLBACK — RSI 44.2, Stoch 2.5, vol 0.79x, close at LOW (CLV 0.0%) |
| TGT | 7.5 | $162.87 | -0.87% | PULLBACK — RSI 43.6, Stoch 6.1, vol 0.79x, close 24.8% of range |
| SIGI | 7.25 | $100.12 | -0.02% | PULLBACK — RSI 44.4, Stoch 18.4, vol 0.73x, 💰CMF+ |
| CROX | 7.0 | $145.92 | -5.10% | PULLBACK — RSI 38.9, Stoch 14.4, vol 0.89x, close at LOW (CLV 4.0%) |
| OGE | 7.0 | $49.83 | +0.50% | PULLBACK — RSI 41.3, Stoch 11.8, vol 0.78x, close mid-range (CLV 51.2%) |
| PSA | 7.0 | $324.66 | -1.78% | PULLBACK — RSI 43.4, Stoch 21.3, vol 0.68x, close at LOW (CLV 0.3%) |
| RYAN | 7.0 | $45.97 | -2.67% | PULLBACK — RSI 42.9, Stoch 16.6, vol 0.66x, close at LOW (CLV 0.9%) |

**⚠️ Two structural defects found in the scan output before any expert ran:**

1. **Every scan stop is exactly 2.00 ATR and every TP2 exactly 2.50 ATR** → identical R1 1.25 and breakeven p 44.4% on all seven names. That is a formula, not a structural level. The panel was told to replace it and every expert did.
2. **No candidate printed a trigger.** All 7 closed below their open (`green=False`); 6 of 7 also finished below the prior close. Five closed in the bottom 5% of their daily range. Per Wyckoff stop-order discipline the correct action on an unconfirmed bar is no order.

## ⚡ Intra-Day Watchlist Snapshot (informational)
| Ticker | Price | %Δ | RSI | Vol | SMA 20 | SMA 50 | SMA 100 | 5d | Verdict |
|--------|------:|----:|----:|----:|-------:|-------:|--------:|----:|---------|
| GOOG | $263.04 | -0.66% | 38.6 | 0.75x | $277.89 | $300.56 | $321.17 | 5🔴/0🟢 | DOWNTREND |
| RDDT | $94.11 | -0.71% | 64.6 | 0.82x | $93.98 | $115.96 | $136.14 | 3🔴/2🟢 | BOUNCE |
| GDDY | $102.16 | -0.67% | 50.7 | 1.14x | $102.52 | $106.39 | $101.53 | 3🔴/2🟢 | DOWNTREND |
| NVDU | $36.18 | -6.10% | 17.6 | 0.41x | $51.45 | $93.25 | $114.66 | 3🔴/2🟢 | DOWNTREND |
| ZS | $253.71 | -1.66% | 57.8 | 0.39x | $244.94 | $230.83 | $204.96 | 4🔴/1🟢 | UPTREND (held — context only) |
| BCC | $57.88 | -4.88% | 29.6 | 1.04x | $64.26 | $70.29 | $74.67 | 3🔴/2🟢 | DOWNTREND |
| FBK | $44.33 | -3.48% | 7.3 | 1.36x | $50.43 | $52.14 | $54.67 | 5🔴/0🟢 | DOWNTREND |
| AMZN | $253.28 | +0.35% | 48.1 | 0.87x | $255.93 | $256.53 | $256.54 | 2🔴/3🟢 | DOWNTREND (held — context only) |
| MRVL | $147.51 | -0.91% | 51.7 | 0.74x | $145.15 | $188.79 | $207.76 | 2🔴/3🟢 | BOUNCE |
| GEV | $703.58 | +2.72% | 42.7 | 0.99x | $750.83 | $835.65 | $900.34 | 2🔴/3🟢 | DOWNTREND |
| MKSI | $195.06 | -1.95% | 45.4 | 0.90x | $201.04 | $213.92 | $244.91 | 3🔴/2🟢 | DOWNTREND |
| OPEN | $0.92 | -9.21% | 27.9 | 1.76x | $1.17 | $1.60 | $2.40 | 4🔴/1🟢 | DOWNTREND |
| ACMR | $36.35 | -4.84% | 33.5 | 0.66x | $42.19 | $49.96 | $63.25 | 3🔴/2🟢 | DOWNTREND |
| AMKR | $29.70 | -2.78% | 37.6 | 0.82x | $33.15 | $38.19 | $44.95 | 3🔴/2🟢 | DOWNTREND |
| CRWV | $39.55 | -2.94% | 38.1 | 0.93x | $46.23 | $56.21 | $71.45 | 4🔴/1🟢 | DOWNTREND |
| WTM | $2031.03 | -0.63% | 18.4 | 0.88x | $2148.22 | $2175.90 | $2136.10 | 4🔴/1🟢 | DOWNTREND |
| ITRN | $50.73 | +1.20% | 64.4 | 0.69x | $47.83 | $49.84 | $51.19 | 1🔴/4🟢 | UPTREND |
| NVDA | $123.62 | -3.07% | 18.6 | 0.62x | $143.74 | $182.63 | $200.45 | 3🔴/2🟢 | DOWNTREND |
| NOAH | $4.99 | +0.40% | 18.6 | 0.39x | $5.51 | $6.45 | $7.41 | 1🔴/4🟢 | DOWNTREND |
| LMAT | $76.32 | +2.54% | 54.0 | 0.80x | $74.42 | $78.90 | $81.53 | 3🔴/2🟢 | BOUNCE |
| XPEL | $37.12 | -3.51% | 38.4 | 0.75x | $38.29 | $41.07 | $44.20 | 3🔴/2🟢 | DOWNTREND |
| AVGO | $348.12 | -0.76% | 62.7 | 1.06x | $326.80 | $334.46 | $353.84 | 1🔴/4🟢 | UPTREND |
| UAL | $108.84 | -3.84% | 50.1 | 0.84x | $106.54 | $106.61 | $111.23 | 3🔴/2🟢 | UPTREND |
| DLB | $53.96 | -1.84% | 32.9 | 0.75x | $56.33 | $59.68 | $59.90 | 3🔴/2🟢 | DOWNTREND |

Watchlist verdicts (monitor, informational): GEV 🔴 WAIT (at Fib 78.6% $753.32), ACMR 🔴 WAIT, CRWV 🔴 WAIT, MRVL ⚠️ BOUNCE. **No watchlist ticker produced a 🟢 entry verdict today.** VIX 24.0; SPY $697.43 RSI 34.1 — broad market is itself oversold.

## 📍 Entry Verdicts & Levels (new entries only)
| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |
|--------|---------|--------|------------|------|----|---------------|
| KIM | ⚪ NO BET | Range / Phase B–C | — | — | — | 0/3 experts pass. No green bar. Close at LOW. |
| TGT | ⚪ NO BET | Markup pullback / B–C | — | — | — | 0/3 pass. 4 consecutive down days, close 24.8% of range. |
| SIGI | ⚪ NO BET (22/40 paper only) | Range / C→D | — | — | — | 0/3 pass. Failed breakout at $106.03, distribution volume. |
| CROX | ⚪ NO BET | Markup → distribution risk | — | — | — | 0/3 pass. −5.10% close at 4% of range; markdown continuation, not spring. |
| OGE | ⚪ NO BET | Markup pullback / B | — | — | — | 0/3 pass. Suspected spring but no volume expansion, no reclaim. |
| PSA | ⚪ NO BET (21/40 paper only) | Markup pullback / B | — | — | — | 0/3 pass. Close at 0.3% of range; 15% cap allows ~1 share. |
| RYAN | ⚪ NO BET | Range / C-ish | — | — | — | 0/3 pass. Close at 0.9% of range; R ceiling under 0.8R. |

**No 📍 entry plan issued today. All 7 candidates rejected by all three experts.**

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents per ticker)

Sizing constants: 1% risk = $107 on the $2,500 daily budget; 15% notional cap = $375.

### KIM | Entry $25.35 | Stop $24.70 | TP1 $25.88 | TP2 $26.23 | R:R 0.86–1.29 | Trigger: NOT PRINTED — close $24.86 at 0.0% of range, 0.80x vol
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (15/40) | Low | Reject. No edge; R1 0.77 needs p 56.5% |
| Wyckoff 2.0 | NO ENTRY | Med | Candidate Spring at range low, unconfirmed. Arm only above $25.35 |
| Medallion | NOT WORTH TESTING | High | Base rate below 44.5% breakeven; N≈1 |

Consensus: **NO BET** — unanimous. Spring candidate at $24.86 low has not reversed; close at the low is a distribution tell. Sizing conflict flagged: 1% risk wants 130 shares, the 15% cap allows 15. Invalidation $24.70. Do-NOT: no market-buy, no entry before a reclaim bar above $25.14 with volume ≥1.0x.

### TGT | Entry $167.05 | Stop $161.40 | TP1 $173.68 | TP2 $176.05 | R:R 1.17–1.59 | Trigger: NOT PRINTED — close $162.87 at 24.8% of range, 0.74x vol
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (17/40) | Low | Reject. Paper-only watch at best |
| Wyckoff 2.0 | STALK / WAIT | Med | No trigger until 167.05; upthrust at 180.86, markdown leg |
| Medallion | NOT WORTH TESTING | High | ~50–56% win at 1.25R = at/below breakeven; Dec retail event risk |

Consensus: **NO BET** — unanimous. 4 consecutive down days into a 24.8% close is distribution, not a shakeout. Stop at $161.40 sits only 1.06 ATR below entry (inside TGT's 3.24% daily range). Invalidation: close below SMA50 $161.22. Reassess only on a reclaim close above $167.05.

### SIGI | Entry $101.80 | Stop $99.41 | TP1 $106.03 | TP2 $106.27 | R:R 0.69–1.87 | Trigger: NOT PRINTED — close $100.12 at 27.3% of range, 0.81x vol
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (22/40 paper only) | Med | Structure unconfirmed; CMF+ contradicts price |
| Wyckoff 2.0 | WATCH | Med | Upthrust at 106.03; markdown, not shakeout |
| Medallion | NOT WORTH TESTING | High | Conditional base rate ~48% vs 44.4% breakeven |

Consensus: **NO BET** — unanimous. Failed breakout at the 6-month high $106.03 (upthrust, close 45% of range) then a 5-session slide on the largest volume of the stretch (538k). TP1 at $103.45 gives R1 0.69 — structurally unprofitable (p 59.2%). Invalidation: close below 20d low $98.44. Do-NOT: treat CMF+ as confirmation when price action says distribution.

### CROX | Entry $157.05 | Stop $145.40 | TP1 $163.15 | TP2 $167.99 | R:R 0.53–0.95 | Trigger: NOT PRINTED — close $145.92 at 4.0% of range, −5.10% day
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (20/40 paper only) | Med | Scan R1 1.25 is fiction — implies stop above price |
| Wyckoff 2.0 | NO ENTRY / STAND ASIDE | High | Markdown continuation, not spring; no climax volume |
| Medallion | NOT WORTH TESTING | High | Base rate ~45% vs 44.4% breakeven; gap risk |

Consensus: **NO BET** — unanimous. The −5.10% bar gapped up, reversed 11.53 pts (1.92 ATR), closed at 4% of range on 0.95x volume — no capitulation expansion. Undercut the 20d low by $0.005 only. R2 0.95 to the 6-month high; **TP1 below 1.0R** (p 65.4%). Invalidation: close below $145.40 → SMA50 $143.70. Do-NOT: buy the falling knife.

### OGE | Entry $50.26 | Stop $49.40 | TP1 $52.60 | TP2 $54.00 | R:R 2.8–4.4 | Trigger: NOT PRINTED — close $49.83 at 51.2% of range, 0.86x vol
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (17/40) | Low | Reject. TP1 0.69R; sizing blows the cap |
| Wyckoff 2.0 | WATCH ONLY | Med | Suspected spring-within-range; no volume expansion, no reclaim |
| Medallion | NOT WORTH TESTING | High | Conditional base rate indistinguishable from unconditional |

Consensus: **NO BET** — unanimous. The one candidate with a mid-range close (+0.50%), but 12-14 did not make a lower low — it undercut 49.51 and reversed on *lighter* volume (0.86x), which is not a confirmed spring. 12-11 was a SOW bar (1.32x vol, close 4% of range). Invalidation: close below $49.41. Do-NOT: treat a 0.5% mid-range close as a confirmed reversal.

### PSA | Entry $333.60 | Stop $324.40 | TP1 $341.61 | TP2 $345.89 | R:R 0.87–1.33 | Trigger: NOT PRINTED — close $324.66 at 0.3% of range, 0.84x vol
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (21/40 paper only) | Med | R1 0.61 → p 62.2%; 15% cap allows 1 share |
| Wyckoff 2.0 | WATCH / NO ENTRY | Med | Potential upthrust 341.61; minor spring tentative |
| Medallion | NOT WORTH TESTING | High | N≈7 effective, t≈0; distribution close |

Consensus: **NO BET** — unanimous. Closed at 0.3% of its range, breaking an 11-day floor at $324.63. The 15% notional cap at $325/share allows **1 share ($333)** — the thesis cannot be expressed; 1% risk wants 8 shares ($2,597 = 104% of budget). Invalidation: close below $324.63 on ≥1.0x volume, or below SMA50 $319.70. Do-NOT: force a position at 1 share.

### RYAN | Entry $48.28 | Stop $45.11 | TP1 $49.27 | TP2 $51.09 | R:R 0.21–0.75 | Trigger: NOT PRINTED — close $45.97 at 0.9% of range, 0.75x vol
| Expert | Verdict | Conf | Action |
|--------|---------|------|--------|
| Thorp | NO BET (15/40) | Low | R1 0.21 → p 83%; no edge at any level |
| Wyckoff 2.0 | NO NEW ENTRY | High | No SC/AR/ST/spring exists; structure too weak |
| Medallion | NOT WORTH TESTING | High | Distribution tell; IPO lockup/index-flow bias |

Consensus: **NO BET** — unanimous. Worst payoff of the batch: TP1 $49.27 = 0.21R, TP2 $51.09 = 0.75R — needs 57% wins at the best target. Stop at $45.11 is 1.89 ATR per the Wyckoff read. Invalidation: close below $45.11 (or $45.00). Do-NOT: arm a buy-stop into a 0.75R ceiling.

## 🚨 Active Positions — informational only (owned by 906420a9f2e2)
| Ticker | Price | Entry | P&L | Regime | RSI | ATR | Monitor flag |
|--------|------:|------:|----:|--------|----:|----:|--------------|
| — | — | — | — | — | — | — | **0 open positions** (monitor: 0 exit signals) |

Desk is **FLAT** — monitor reports 0 open positions, cash ready. No exit flag to escalate. Position actions belong to 906420a9f2e2.

## 📈 Journey Snapshot
| Account | Capital | Deployed | Total | Today | Target |
|---------|--------:|---------:|------:|------:|--------|
| Journey | $9,680.02 | $465.11 (5/5) | $10,145.13 🟢 | +$0.00 (+0.00%) | $100/day (1%) |

| Ticker | Entry→ | R | Days | Status |
|--------|-------:|--:|-----:|--------|
| ARKW | $154.06→$151.38 | -0.4R | 4d | 🔴 |
| HUBS | $240.51→$239.86 | -0.0R | 4d | 🔴 |
| ZM | $109.84→$106.30 | -0.5R | 4d | 🔴 |
| BCO | $127.46→$125.57 | -0.3R | 6d | 🔴 |
| VSTS | $16.52→$16.84 | +0.2R | 1d | 🟢 |

Stats: Trades 10 | W 5 / L 5 | Win rate 50% | Total R +1.54 | Avg R +0.15 | Total P&L +$145.12 | PF 1.38 | Max DD 1.7% | vs $100 target 145%
VIX 24.0 · 1,417 stocks scanned.

Long-term (context): VOO $641.02 (-1.14%, RSI 34.6, -10.8% off 52w high) and VXUS $77.42 (-1.07%, RSI 45.4, -12.6% off 52w high) both flagged DCA zone — owned by the LT job, not this one.

## 📋 SUMMARY — All Entry Points
| Ticker | Side | Entry | Stop | TP1 | TP2 | R:R | Trigger State | Expert Consensus | Budget $2,500 |
|--------|------|------:|-----:|----:|----:|----:|---------------|------------------|--------------|
| KIM | Long | — | — | — | — | — | NOT PRINTED | 0/3 — NO BET | $0 deployed |
| TGT | Long | — | — | — | — | — | NOT PRINTED | 0/3 — NO BET | $0 deployed |
| SIGI | Long | — | — | — | — | — | NOT PRINTED | 0/3 — NO BET (22/40) | $0 deployed |
| CROX | Long | — | — | — | — | — | NOT PRINTED | 0/3 — NO BET (20/40) | $0 deployed |
| OGE | Long | — | — | — | — | — | NOT PRINTED | 0/3 — NO BET | $0 deployed |
| PSA | Long | — | — | — | — | — | NOT PRINTED | 0/3 — NO BET (21/40) | $0 deployed |
| RYAN | Long | — | — | — | — | — | NOT PRINTED | 0/3 — NO BET (15/40) | $0 deployed |

**Budget used: $0 of $2,500. No new entry orders.**

## 🏁 Final Results (3-expert consensus on the day's best entry)
| Ticker | Best Call | Direction | Size | Entry | Stop | TP | R:R | Expert Consensus | Invalidation | Catalyst risk | Budget $2,500 |
|--------|-----------|-----------|-----:|------:|-----:|---:|----:|------------------|--------------|---------------|--------------|
| SIGI | Highest score of the day, still NO BET | — | 0 | — | — | — | 1.87 R2 | 0/3 — PAPER ONLY 22/40 | Close < $98.44 | Earnings / P&C rate cycle | $0 |
| PSA | Second-highest, NO BET | — | 0 | — | — | — | 1.33 R2 | 0/3 — PAPER ONLY 21/40 | Close < $324.63 | 10y yield repricing | $0 |
| CROX | NO BET | — | 0 | — | — | — | 0.95 R2 | 0/3 — PAPER ONLY 20/40 | Close < $145.40 | Gap risk post −5% day | $0 |

**The day's best entry is no entry.** All 7 candidates failed the ≥25/40 Thorp bar (best: SIGI 22/40), all failed the printed-trigger requirement (0 green bars), and the scan's own levels were a uniform 2.00-ATR formula rather than structural — the panel replaced them with real structure and every replacement produced R1 < 1.0 on at least one target. SPY is RSI 34.1 at $697.43: the broad market is oversold, so a lone RSI-44 pullback has no relative-strength case either.

**Re-arm watchlist (no orders placed):**
- SIGI — buy-stop $101.80 above trigger bar, stop $99.41, only on a close > $101.75 with vol ≥ 1.2x
- PSA — buy-stop $333.60 above close > $333.33 on ≥ 1.0x vol (note: 15% cap = 1 share)
- OGE — buy-stop $50.26 above close > $50.23 with vol > 1.3x (SOS bar; R2 2.8)
- TGT — buy-stop $167.05, stop $161.40 (1.06 ATR — inside noise)
- CROX — buy-stop $157.05, stop $145.40 (R2 0.95 — do not arm)
- RYAN — buy-stop $48.28, stop $45.11 (R2 0.75 — do not arm)
- KIM — buy-stop $25.35, stop $24.70 (needs spring reclaim first)
"""

with open("/root/.hermes/profiles/trader/scripts/daily_entry_report.md", "w") as handle:
    handle.write(REPORT)

print(f"wrote daily_entry_report.md — {len(REPORT)} chars, {REPORT.count(chr(10))} lines")
