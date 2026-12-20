Daily Best Entry Report — Full Scan → Signals → 3-Expert → Summary

⚠️ SCOPE / OWNERSHIP (hard rule — read first)
- This job is a NEW-ENTRY scanner only.
- Do NOT issue trim / exit / stop-change / resize instructions for OPEN positions (ZS, AMZN, or any other holding). Those decisions belong exclusively to cron job 906420a9f2e2 ("Entry Monitor + 3 Experts"), which owns the 04:30 position review.
- If a monitor artifact shows an exit signal for an open position, record it as informational context only ("see 04:30 position review") and do NOT re-decide it, do not soften it, do not override it.
- Never double-add a ticker already held. No new entry may push the day's new-entry budget past $2,500.

## STEP 1: Full Scan (find candidates)
Run: /usr/local/lib/hermes-agent/venv/bin/python3 /root/.hermes/profiles/trader/scripts/daily_market_scan.py
- Scans the 1,463-ticker US universe via TradingView bulk API
- Collect ALL stocks with actionable setups (🟢 verdicts, RSI<45, near support)
- Rank by composite score, keep top 5-8 candidates

## STEP 2: Select → Signals Watchlist (narrow down)
From Step 1 candidates + watchlist (GOOG RDDT GDDY ZS BCC FBK AMZN MRVL GEV WTM ITRN NVDA):
- Keep only genuine entry signals (🟢 verdict); apply liquidity filter (>$500M mcap, >$2M daily volume)
- ZS and AMZN are already held → context only, NEVER new-entry candidates
- Result = Signals Watchlist for the day (max 5 tickers)

## STEP 3: 3-Expert Analysis — MANDATORY delegate_task (3 independent subagents)
For the surviving tickers, call delegate_task ONCE PER BATCH with three tasks per ticker (one task per expert skill):
  1. thorp-edge-evaluation → edge score /40 (execute ≥25), BET / NO BET, exact trigger, stop, TP1/TP2 in R, size at 1% risk (~$107, 15% notional cap)
  2. wyckoff-2-0-trader → phase, SC/AR/ST/spring/LPS, entry candle reference, stop below which candle low, invalidation
  3. medallion-pattern-recognition → base rates 5/10/20d vs unconditional, hit rates, sample-size + survivorship caveats
Rules for delegation:
- Each child knows NOTHING of this conversation — pass a self-contained brief: price, RSI, SMA20/50/100, EMA200, ATR, 52w high/low, last 10 daily OHLCV bars, earnings date if known, plus "1% risk = ~$107, Wyckoff stop-order discipline (buy-stop above trigger candle high, stop below candle low, never market-buy)".
- Ask each for under 250 words and an explicit verdict line.
- Keep ≤10 subagent tasks in flight at once; run batches sequentially.
- NO PLACEHOLDERS: run the scan for real; every surviving ticker gets all three expert verdicts.

## STEP 4: Read artifacts (context only)
- /root/.hermes/profiles/trader/scripts/entry_monitor_report.md (watchlist snapshot rows + any position flags — informational)
- /root/.hermes/profiles/trader/scripts/lt_entry_report.md (VOO/VXUS, if present)
- /root/.hermes/profiles/trader/scripts/journey_report.md (Journey capital/stats)
Use these for tables and Journey stats. Position actions stay with 906420a9f2e2.

## STEP 5: Write Summary Report
CRITICAL — FILE WRITE: write with terminal python (the write_file tool refuses overwrites):
python3 - <<'PYEOF'
with open('/root/.hermes/profiles/trader/scripts/daily_entry_report.md', 'w') as f:
    f.write(report_content)
PYEOF

Structure (markdown tables mandatory, no free-form blocks):
```
# 📊 Daily Entry Report — [Date] ICT
## 🔍 Full Scan Results
Scanned: N stocks | Candidates: [N]
| Ticker | Score | Price | %Δ | Setup reason |

## ⚡ Intra-Day Watchlist Snapshot (informational)
| Ticker | Price | %Δ | RSI | Vol | SMA 20 | SMA 50 | SMA 100 | 5d | Verdict |

## 📍 Entry Verdicts & Levels (new entries only)
| Ticker | Verdict | Regime | Entry Zone | Stop | TP | Trigger/Notes |

## 🧠 3-Expert Analysis (delegate_task — 3 independent subagents per ticker)
### [TICKER] | Entry | Stop | TP1 | TP2 | R:R | Trigger: PRINTED / NOT PRINTED — evidence
| Expert | Verdict | Conf | Action |
Consensus: [direction, size, stop, invalidation, catalyst risk, do-NOT] | Budget $2,500

## 🚨 Active Positions — informational only (owned by 906420a9f2e2)
| Ticker | Price | Entry | P&L | Regime | RSI | ATR | Monitor flag |
No recommendations here. If an exit flag exists, write "pending 04:30 position review".

## 📈 Journey Snapshot
| Account | Capital | Deployed | Total | Today | Target |
| Ticker | Entry→ | R | Days | Status |
Stats: [W/L, PF, max DD]

## 📋 SUMMARY — All Entry Points
| Ticker | Side | Entry | Stop | TP1 | TP2 | R:R | Trigger State | Expert Consensus | Budget $2,500 |
```

## 🏁 Final Results (3-expert consensus on the day's best entry)
| Ticker | Best Call | Direction | Size | Entry | Stop | TP | R:R | Expert Consensus | Invalidation | Catalyst risk | Budget $2,500 |
One row per candidate that earned a 🟢/🟡 plan. This is the LAST analytical block.

## STEP 6: Deliver — ONE daily report file to the user's DM
a. git add + commit + push (cd /root/.hermes/profiles/trader/scripts)
b. End the response with exactly: MEDIA:/root/.hermes/profiles/trader/scripts/daily_entry_report.md
   (DM 2135517501 — this is the single consolidated daily report, no other md delivery)

IMPORTANT:
- FILE WRITE via terminal python heredoc
- Flow is LINEAR: full scan → filter → 3-expert via delegate_task → consolidate → summary
- ONE .md file to the user's DM
- SUMMARY table (Trigger State + Expert Consensus + Budget) MANDATORY
- Silent if: no scan candidates AND no watchlist signals AND no LT triggers → no file, no message
