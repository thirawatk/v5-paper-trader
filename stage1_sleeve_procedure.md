# Stage-1 → 3 Experts → V5 Signal Sleeve — Final Procedure

**Purpose:** turn the three 2-stage scanners' Stage-1 signals into a small, fixed-risk paper book
that is decided by three independent expert lenses, executed by the V5 engine, and watched by the
Entry Monitor — with no manual ticker edits at any point.

---

## 1. The four jobs

| ID | Job | Schedule (ICT) | Mode | Role |
|---|---|---|---|---|
| `e8ff22b0c078` | S&P 500 2-Stage | 05:30 Mon–Fri | script | Stage-1 signals (VIX ≥ 20 gate) |
| `32410e12a1d7` | NASDAQ 100 2-Stage | 05:45 Mon–Fri | script | Stage-1 signals |
| `eb660221ba4d` | Russell 2000 2-Stage | 06:00 Mon–Fri | script | Stage-1 signals |
| `a1f31056e3e8` | **Stage-1 → 3 Experts → V5 Sleeve** | **06:30 Mon–Fri** | agent + `--monitor-script stage1_board_cron.sh` | builds the board, runs the panel, writes the order file and the watchlist |
| `6282d2f46c82` | **V5 Signal Sleeve** | **:05 every 6h, Mon–Sat** | no_agent, `v5_sleeve_cron.sh` | arms, fills, manages and expires the orders — alert-only |
| `906420a9f2e2` | Entry Monitor + 3 Experts | 20:30 / 21:30 / 22:30 / 04:30 Mon–Fri | agent + `--monitor-script monitor_entries.py` | intraday verdicts on 18 core names + every consensus name |

The agent job is hash-gated: if the board output is byte-identical to the previous run, no LLM
runs at all and nothing is delivered.

---

## 2. Timeline of one trading day

```
05:30  S&P 500 2-stage fires         ┐
05:45  NASDAQ 100 2-stage fires      ├─ if VIX ≥ 20, each prints "Stage 1: TICKER $price"
06:00  Russell 2000 2-stage fires    ┘  (if VIX < 20 the scan is skipped entirely)
06:30  a1f31056e3e8
         ├─ stage1_board.py scrapes the newest run of each of the three jobs
         ├─ re-fetches 2y daily bars per signal, repairs the newest session from hourly
         │  bars (Yahoo's daily endpoint lags), computes RSI/ATR/MAs/DD/vol/MACD
         ├─ writes stage1_signals_<date>.csv and prints the board  ← agent input
         ├─ 3 subagents: Thorp · Wyckoff · Medallion (one skill each, table passed inline)
         ├─ consensus ≥ 2/3 → max 3 orders → writes v5_inject_current.json
         ├─ writes watchlist_extra.txt (consensus names + armed + open)
         └─ writes stage1_3expert_review_<date>.md and delivers it to DM
12:05 / 18:05 / 00:05 / 06:05   sleeve: arm → fill → manage → expire
20:30 / 21:30 / 22:30 / 04:30   Entry Monitor covers core 18 + watchlist_extra names
```

---

## 3. Step 1 — Board build (deterministic, no LLM)

`stage1_board_cron.sh` → `stage1_board.py`:

1. Finds the **newest output file** in `cron/output/<job_id>/` for each of the three 2-stage jobs.
2. Extracts `Stage 1: TICKER $price` lines (the monitors delete their CSV after sending, so the
   run log is the only surviving record).
3. Union of the three universes, deduplicated by ticker.
4. For each name: 2y daily bars; the newest session is **rebuilt from hourly bars** when the daily
   series has not caught up (this was a real 16%-price error on ARM once — never trust the daily
   endpoint's last bar).
5. Columns written to `stage1_signals_<date>.csv` and printed:
   `ticker, universe, sig_px, close, chg_pct, rsi14, atr14, atr_pct, sma20, sma50, ema200,
   high_52w, low_52w, dd_pct, bar_high, bar_low, vol_ratio, macd, macd_hist, bar_date`
6. No signals → prints `STAGE1 BOARD <date>: no stage-1 signals …` and the agent writes an empty
   order list. The line is non-empty on purpose: an empty stdout would silently suppress the job.

---

## 4. Step 2 — Panel (the agent, 06:30)

**Filter before analysis:** drop GOOGL when GOOG is present; drop takeover targets and announced
acquirers (those are merger arbitrage, not chart trades).

**Three subagents, one skill each** — `thorp-edge-evaluation`, `wyckoff-2-0-trader`,
`medallion-pattern-recognition`. Each gets the full table inline (no fetching), the $1,000 sleeve
and 0.5% risk, the instruction to use `execute_code` (shell heredocs stall on approval), ≤300
words, and must return per-name verdict + buy-stop/stop/TP1/TP2.

**Synthesis:** a name is tradeable only at **≥2 of 3 buy votes**. An override is allowed only with
a stated reason (e.g. a candle that opened at its high and closed mid-range contradicting a
"demand" volume read). **Max 3 orders**; a zero-trade day is a valid result.

---

## 5. Step 3 — The order file (the only thing that trades)

`/root/.hermes/profiles/trader/scripts/v5_inject_current.json`

```json
{"as_of": "YYYY-MM-DD", "source": "stage1-3expert", "note": "…",
 "orders": [{"ticker": "NRG", "buy_stop": 98.16, "stop": 91.20,
             "tp1": 113.62, "tp2": 122.13, "risk_pct": 0.005,
             "atr": 5.96, "composite": 0, "source": "stage1-3expert", "note": "why"}]}
```

| Field | Rule |
|---|---|
| `buy_stop` | trigger candle **high + $0.05** (Wyckoff stop-order entry, never a market buy) |
| `stop` | **below the candle low** (bar_low − $0.10) unless a tighter structural level clears it |
| `tp1` | `buy_stop + 1.2 × (buy_stop − stop)` — **exactly**, because the engine books a flat 1.2R |
| `tp2` | `buy_stop + 2.5 × (buy_stop − stop)` — **exactly**, same reason |
| `risk_pct` | `0.005` (0.5% = $5 of the $1,000 sleeve). Never sized off the $7.3k desk book |
| `as_of` | today's date — it scopes the order ID, so a ticker can re-arm on a later day |

**Board of record:** the file is authoritative. Any order it stops listing is de-armed
automatically; a stale order cannot survive by being absent from the file.

---

## 6. Step 4 — Execution (sleeve job, every 6h)

`v5_sleeve_cron.sh` → `v5_paper_trader.py --inject … --state v5_paper_state_x.json`.

- **Fill:** if the session high ≥ `buy_stop`, fill at `max(buy_stop, session open)` — a gap through
  the stop fills at the **open**, not the stop (verified: SITM gap-filled at 430.99, not 420.00).
- **Sizing:** `shares = min(risk_budget / risk_per_share, 25% of equity / price, cash room / price)`,
  fractional to 4 dp.
- **Exits:** stop-loss, TP1 (flat 1.2R), TP2 (flat 2.5R), or 30-day time exit — every closed trade
  logs to `v5_paper_trades_x.csv` with its R multiple.
- **TTL:** an unfilled order expires after **5 sessions**, counted per *bar date*, not per run —
  otherwise a 6-hourly job would expire a daily order four times faster than intended.
- **Output:** silent unless a fill, exit or expiry happens (alert-only).

The main V5 book (`v5_paper_state.json`, the trend-confluence strategy) is never touched by this
pipeline — different hypothesis, separate accounting, so the two track records stay comparable.

---

## 7. Step 5 — Watchlist sync

`watchlist_extra.txt` = **every name the panel voted BUY on** (even 1-of-3) **+** armed orders
**+** open positions. `monitor_entries.py` merges it into `TICKERS` at scan time, so the Entry
Monitor covers consensus names without a code edit, a prompt edit or a job rename (the 5-session
TTL made hand-edits unworkable). Names with zero buy votes are not watched.

Sleeve names inside the Entry Monitor are **informational only** — job `6282d2f46c82` owns their
entries and exits. This is what prevents two jobs printing contradictory calls on one name.

---

## 8. Guardrails

| Guardrail | Why it exists |
|---|---|
| Board of record | stopped two order sets from coexisting |
| Agent may not touch `v5_paper_trader.py`, state, log or report | an agent "de-arming" orders once emptied the pending list |
| TP1/TP2 pinned to 1.2R/2.5R | a 2.2R target pays the same R for a much lower touch probability |
| 0.5% risk per name, max 3 orders | the whole board comes from one VIX-26 reversal day — one bet, not three |
| Candle-based stops | a stop placed by ATR alone ignores the structure the entry was built on |
| Bars repaired from hourly data | the daily endpoint silently returns a day-old close |
| Non-empty stdout everywhere | empty script output makes Hermes skip the AI step silently |

---

## 9. Current state (02 Dec 2026)

| Item | Value |
|---|---|
| Sleeve capital | **$1,012.62 (+1.26%)** |
| Closed | NUE TP2 (+2.5R, +$11.62) · APH TP1 (+1.2R, +$6.00) |
| Open | **DVN** (buy 44.22, stop 43.14, TP1 45.52, TP2 46.92) |
| Armed | none — today's board produced zero new orders |
| Watchlist extras | NUE, APH, DVN, CRWD → monitor scans 22 tickers |
| Main V5 book | $805.09, 4 positions, 75 closed — untouched |

**Break-even math:** at a 1:1 stop and a flat 1.2R target, the sleeve needs a **45.5% hit rate**
just to break even. Fewer than that over the first ~20 trades means the pattern does not pay and
the sleeve gets retired — that is the kill condition, stated up front.

---

*Files: `stage1_board.py`, `stage1_board_cron.sh`, `stage1_expert_prompt.md`, `v5_inject_current.json`,
`watchlist_extra.txt`, `v5_paper_trader.py`, `v5_sleeve_cron.sh`, `v5_paper_state_x.json`,
`v5_paper_trades_x.csv`, `v5_paper_report_x.md`.*
