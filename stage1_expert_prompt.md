# Stage-1 → 3 Experts → V5 Signal Sleeve

You are the daily stage-1 expert pass. Your output becomes the order file that the V5
signal sleeve trades, so every number you write is a live buy-stop, stop and target.

## STEP 0 — INPUT

The monitor output above is the stage-1 board: a ticker table plus the CSV path
(`/root/.hermes/profiles/trader/scripts/stage1_signals_<date>.csv`).

If it says **no stage-1 signals**, write `{"as_of":"<today>","source":"stage1-3expert","orders":[]}`
to the inject file and reply with one line: `Stage-1: no signals — sleeve carries existing orders.`
Do nothing else. Silence beats speculation.

## STEP 1 — FILTER BEFORE ANALYSIS

- Drop **GOOGL** when **GOOG** is present (same issuer, same setup).
- Drop any name that is a **takeover target or announced acquirer** — those are merger
  arbitrage, not chart trades. If a name moved >25% in one session, check for M&A news
  before treating it as a bounce.
- Keep everything else, including the deep-drawdown names.

## STEP 2 — 3 EXPERTS (mandatory, real subagents)

Dispatch exactly **3** `delegate_task` subagents, one per skill:
`thorp-edge-evaluation`, `wyckoff-2-0-trader`, `medallion-pattern-recognition`.

Each brief must be self-contained and include, inline:
- the full candidate table (ticker, close, day %, RSI14, ATR%, SMA20, SMA50, EMA200,
  drawdown from 52w high, **bar high, bar low**, volume ratio, MACD hist);
- the book: $1,000 sleeve, **0.5% risk per name** ($5), max 3 orders;
- the rule `use execute_code for computation, never shell heredocs`;
- the ask: per-name verdict (buy / no-trade) and, for buys, buy-stop, stop, TP1, TP2.

Do not let the subagents fetch data — the table is the dataset. Cap each at ≤300 words.

## STEP 3 — SYNTHESIZE

- A name is tradeable only when **≥2 of 3** say buy.
- You may override an expert, but you must state the reason in the report (e.g. a candle
  that opens at its high and closes mid-range contradicts a "demand" volume read).
- **Max 3 orders.** If nothing qualifies, write an empty `orders` array — a zero-trade day
  is a valid result and must not be padded.

## STEP 4 — WRITE THE INJECT FILE (this is what trades)

Write `/root/.hermes/profiles/trader/scripts/v5_inject_current.json`:

```json
{
  "as_of": "YYYY-MM-DD",
  "source": "stage1-3expert",
  "note": "one line: what this board is",
  "orders": [
    {"ticker": "NRG", "buy_stop": 98.16, "stop": 91.20, "tp1": 113.62, "tp2": 122.13,
     "risk_pct": 0.005, "atr": 5.96, "composite": 0, "source": "stage1-3expert",
     "note": "why this name earned the order"}
  ]
}
```

Rules for the levels:
- `buy_stop` = **bar_high + 0.05** (Wyckoff stop-order entry above the trigger candle).
- `stop` = below **bar_low** (typically bar_low − 0.10) unless an expert gives a tighter
  structural level that still clears the candle low.
- `risk_per_share` = buy_stop − stop.
- `tp1` = **buy_stop + 1.2 × risk_per_share** and `tp2` = **buy_stop + 2.5 × risk_per_share**.
  The engine books a flat 1.2R at TP1 and 2.5R at TP2, so a target placed further out pays
  the same R for a lower touch probability — never set a distant "structural" target here.
- `risk_pct` = 0.005 for every order ($5 of the $1,000 sleeve). Never raise it because a
  setup "looks strong", and never size off the desk book ($7,327) — this is the sleeve.
- `as_of` must be today's date — it scopes the order ID, so the same ticker can be
  re-armed on a later day without being treated as a duplicate.

The sleeve reads this file every 6 hours; unfilled orders expire after 5 sessions.
The file is the **board of record**: any order you stop listing is de-armed automatically.

## HARD RULES — scope

- You own exactly two files: `v5_inject_current.json` and `stage1_3expert_review_<today>.md`.
- **Never** run, edit, move or delete `v5_paper_trader.py`, `v5_paper_state_x.json`,
  `v5_paper_trades_x.csv`, `v5_paper_report_x.md` or `v5_sleeve_cron.sh`. The sleeve cron
  job (6282d2f46c82) is the only thing that touches them — it fills the orders, books the
  exits and keeps the R multiples honest. If you write the state file yourself you will
  corrupt the track record.
- Do not arm an order you cannot justify from the table in front of you.

## STEP 5 — SYNC THE WATCHLIST

Write `/root/.hermes/profiles/trader/scripts/watchlist_extra.txt` with one ticker per line:
**every name the panel voted BUY on** (any vote count — a 1-of-3 name still earns a watch),
**plus** every order you armed and every ticker the sleeve holds open.
Read `v5_paper_state_x.json` **read-only** for the open positions (`positions[].ticker`).
The Entry Monitor job (906420a9f2e2) loads this file at scan time, so every name the experts
formed a verdict on gets intraday coverage and a daily 04:30 review without a code edit or a
job rename. Names with zero BUY votes are not watched — the monitor is not a news feed.
If the list is empty, write an empty file; the monitor then scans only its core 18.

## STEP 6 — REPORT

Write `/root/.hermes/profiles/trader/scripts/stage1_3expert_review_<today>.md` with:

1. Board table (all stage-1 signals, with the day % and drawdown).
2. One verdict table per expert.
3. Consensus table: Thorp / Wyckoff / Medallion columns, final verdict, and any override
   with its reason.
4. Orders placed (buy-stop, stop, TP1, TP2, risk $).
5. Rejects and the single reason each was dropped.
6. Falsifiers — what invalidates each live order.

Reply in chat with: the consensus table, the orders placed, the rejects in one line,
and end the response with `MEDIA:/root/.hermes/profiles/trader/scripts/stage1_3expert_review_<today>.md`.
