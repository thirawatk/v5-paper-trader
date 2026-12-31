report = r"""# 📊 Daily Entry Report — Tue 29 Dec 2026 ICT

## 🔍 Full Scan Results
Scanned: 1,218 stocks (2,283 market rows / 1,463-ticker universe) | Candidates (score ≥7.0): **0**

**Near-miss (below floor):** 1 name — CLX 6.5

| Ticker | Score | Price | %Δ | Setup reason |
|---|---|---|---|---|
| CLX | 6.5 | $103.88 | -1.85% | PULLBACK — below SMA20 $109.71, above SMA50 $102.78; Stoch 9.9; RSI 42.5; vol 1.11x; closed at 14% of range |

**Filter outcome:** zero candidates cleared the 7.0 composite floor. CLX (NYSE, $12.8B mcap, ~2.2M avg vol) clears the liquidity floor and was reviewed as the day's only near-miss. Watchlist names (GOOG, RDDT, GDDY, ZS, BCC, FBK, AMZN, MRVL, GEV, WTM, ITRN, NVDA, ACMR, AMKR, CRWV, OPEN) showed no 🟢 entry verdict in the monitor snapshot. ZS and AMZN are held → context only.

## ⚡ Intra-Day Watchlist Snapshot (informational)

| Ticker | Price | %Δ | RSI | Vol | SMA 20 | SMA 50 | SMA 100 | 5d | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| CLX | $103.88 | -1.85% | 42.5 | 1.11x | $109.71 | $102.78 | $97.81 | 3🔴/2🟢 | 🟡 WATCH — NO BET |

## 📍 Entry Verdicts & Levels (new entries only)

| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |
|---|---|---|---|---|---|---|
| CLX | 🟡 WATCH — NO BET | PULLBACK (below SMA20, above SMA50) | buy-stop $106.40 (above 12-28 high $105.85) — NOT armed | $102.70 (below 12-23 low $103.24, 1.25 ATR) | $111.30 | Trigger NOT PRINTED — last bar closed 14% of range on 1.11x vol; no SOS bar, no Wyckoff event |

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents per ticker)

### CLX | Entry $106.40 (buy-stop) | Stop $102.70 | TP1 $108.50 | TP2 $111.30 | R:R 0.32 / 0.90–1.32 | Trigger: NOT PRINTED — 12-28 close 14% of range, 1.11x vol, 6 lower lows since 12-11

| Expert | Verdict | Conf | Action |
|---|---|---|---|
| thorp-edge-evaluation | **NO BET** — 19/40 (below 25 proceed bar) | High | Stand aside; fails edge-test vs SPY |
| wyckoff-2-0-trader | **NO TRADE** — no Wyckoff event (no SC/AR/ST/Spring/LPS/SOS); marking-down falling knife | High | Only a volume-expanding SOS above $106.40 would open a conditional long |
| medallion-pattern-recognition | **NO BET** — conditional base rates fail all horizons; t≈1.7 < 3.0; n_eff=1 | High | Statistics fail the Medallion bar |

**Key math (recomputed from approved levels):** entry $106.40, stop $102.70 (risk $3.70 = 1.25 ATR). TP1 $108.50 → **R1 0.32, breakeven p = 1/(1+0.32) = 75.7%** — R1 far below 1.0, structurally unprofitable. TP2 $111.30 → R2 1.32, breakeven p = 43.0%. The Thorp child's own tuple ($106.40 / $99.86, risk $6.54 = 2.20 ATR) is worse still: TP1 $108.50 → R1 0.32 (be 75.7%), TP2 $112.30 → R2 0.90 (be 52.6%); it also breaches the 15% notional cap (16 sh × $106.40 = $1,702 vs cap $1,605). The screener's "R 1.25" used the *last close* $103.88 as entry with a $97.95 stop (2.00 ATR) — that is not a Wyckoff trigger price, and at the required buy-stop above $105.85 the same stop gives R1 0.44.

**Base rate caveat:** CLX's own 6-month history (n=28 conditional bars where RSI<45 AND close<SMA20) — 5d hit 35.7% / mean −1.92% vs unconditional 53.3% / +0.45%; 10d 35.7% / −2.34% vs 56.4% / +1.30%; 20d 60.7% / +0.49% vs 66.4% / +3.46%. Conditional mean is **worse than unconditional at all three horizons**. Selected from a 1,463-ticker scan → multiple-testing hurdle far above t=3.0; n_eff ≈ 1 (one name, one regime, no out-of-sample split). Volume gate warning: 1.11x on a close at 14% of range is distribution, not accumulation.

**Consensus:** NO ENTRY. Direction: neutral/skip. Invalidation: break below $103.24 (20d low) targets $99.50 (SMA100/EMA200 confluence). Catalyst risk: no confirmed earnings date — unpriced gap risk. Do NOT market-buy the pullback; do NOT lower the stop to rescue the R multiple — the binding constraint is the trigger price and the absent SOS bar, not the stop.

## 🚨 Active Positions — informational only (owned by 906420a9f2e2)

| Ticker | Price | Entry | P&L | Regime | RSI | ATR | Monitor flag |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | No open paper-desk positions (book flat, cash $7,326.71) |

Monitor report shows **0 open positions, 0 exit signals, 27 tickers watched, 5 entry verdicts**. Position decisions belong to 906420a9f2e2. Note: the 04:30 monitor's 🟢 UPTREND verdicts on AMZN and GEV are context only — AMZN is held and cannot be re-entered as a new position.

## 📈 Journey Snapshot

| Account | Capital | Deployed | Total | Today | Target |
|---|---|---|---|---|---|
| Journey (10-position sleeve) | $9,680.02 | $465.11 (5/5) | $10,145.13 | $0.00 | $100/day (1%) |

| Ticker | Entry→ | R | Days | Status |
|---|---|---|---|---|
| ARKW | $154.06→$151.38 | -0.4R | 4d | 🔴 |
| HUBS | $240.51→$239.86 | -0.0R | 4d | 🔴 |
| ZM | $109.84→$106.30 | -0.5R | 4d | 🔴 |
| BCO | $127.46→$127.63 | +0.0R | 16d | 🟢 |
| VSTS | $16.52→$16.67 | +0.1R | 11d | 🟢 |

Stats: W/L 5/5 (50% WR) | Total R +1.54 (avg +0.15) | Total P&L +$145.12 | PF 1.38 | Max DD 1.7% | VIX 15.6

## 📋 SUMMARY — All Entry Points

| Ticker | Side | Entry | Stop | TP1 | TP2 | R:R | Trigger State | Expert Consensus | Budget $2,500 |
|---|---|---|---|---|---|---|---|---|---|
| CLX | Long (conditional) | $106.40 buy-stop | $102.70 | $108.50 | $111.30 | 0.32 / 1.32 | NOT PRINTED | 3/3 NO BET / NO TRADE | $0 deployed |

**No entries today.** The scan cleared zero names at the 7.0 floor; the one near-miss (CLX 6.5) was rejected by all three experts on measured expectancy: 19/40 Thorp score, no Wyckoff structure event, conditional base rates below unconditional at every horizon, t≈1.7 vs the t>3 Medallion bar. CLX becomes actionable only if a wide-range SOS bar closes in the upper third of its range on ≥1.5–2.5x volume expansion above $106.40 AND R1 recomputes ≥1.0 — with entry $106.40 that requires TP1 ≥ ~$112, not the current $108.50.

## 🏁 Final Results (3-expert consensus on the day's best entry)

| Ticker | Best Call | Direction | Size | Entry | Stop | TP | R:R | Expert Consensus | Invalidation | Catalyst risk | Budget $2,500 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CLX | NO BET | — | 0 shares | $106.40 buy-stop (not armed) | $102.70 | $108.50 / $111.30 | 0.32 / 1.32 | 3/3 NO BET or NO TRADE | Close < $103.24 (20d low) → $99.50 | Unknown earnings date — unpriced gap | $0 |

**Bottom line:** zero qualifying scan candidates, zero watchlist 🟢 signals, one near-miss rejected 3/3. No capital deployed today. Watch CLX for a volume-expanding SOS bar above $106.40; without it, stand aside.
"""
with open('/root/.hermes/profiles/trader/scripts/daily_entry_report.md', 'w') as f:
    f.write(report)
print("written", len(report))
