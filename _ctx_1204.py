#!/usr/bin/env python3
"""Write the shared market-context block handed to all three expert subagents."""

CONTEXT = """MARKET CONTEXT — Fri 04 Dec 2026 04:30 ICT (post-close of Thu 03 Dec 2026 US session)
Data source: Yahoo daily bars (TradingView unavailable this run). Monitor RSI is a SIMPLE average;
all RSI values below are WILDER RSI14.

SPY REGIME: close $739.18 (-0.04%), O 733.10 H 740.73 L 732.98, volume 0.55x of 20d average,
Wilder RSI 49.6, ATR $13.15, SMA20 $734.33, SMA50 $754.68.
- Above the $732.71 gate by +0.88%, above SMA20 by +0.66%, still -2.05% below SMA50.
- Fifth straight gate-clearing session but volume has collapsed: 0.63 -> 0.94 -> 0.66 -> 0.54 -> 0.55.
- Price grinding up into prior highs on shrinking participation = range rally, not markup.

DESK BOOK: FLAT. 0 open positions. Equity $7,326.71 cash. 1% risk unit = $73.27.
4% single-name notional cap = $293.07 (this cap binds before the risk unit on every name here).
No position decisions exist this run — only entry decisions.

VOLUME GATE: every plan below requires its trigger close on >=1.2x or >=1.3x of the 20-day average.
Every name's LAST close printed 0.55-0.71x. Nothing has armed.

CANDIDATES (trigger = close above level ON the stated volume gate; then buy-stop above that bar's high;
size = risk$/stop-distance, capped at 4% notional):
  AMZN  close 258.78 (-1.41%) | Wilder RSI 50.9 | ATR 9.84 | SMA20 259.69 / SMA50 255.70
        bars: 11/25 L235.96 C244.43 (spring, 1.24x) | 11/30 H261.19 C258.74 (0.91x)
              12/01 O254.20 H262.96 C262.48 (1.13x) | 12/02 H267.00 C262.47 (1.13x)
              12/03 O258.15 H260.96 L255.18 C258.78 (0.68x)
        prior plan: entry >$261.19 on >=1.3x, stop 251.15, TP1 267.74, TP2 275.34.
        ALT pullback entry: $255.50-259.47 zone (SMA50 255.70), stop 251.15, TP1 267.74, TP2 275.34.
        geometry: breakout 261.19 -> stop 10.04 (1.02 ATR) R1 1.41 / R2 1.41; standard 1 share, risk $10.04 (0.14%).
                  pullback 255.70 -> stop 4.55 (0.46 ATR!) R1 2.65 / R2 4.32; 1 share, risk $4.55 (0.06%).
  GOOG  close 287.74 (-0.26%) | Wilder RSI 47.9 | ATR 10.81 | SMA20 282.62 / SMA50 309.60
        bars: 11/25 L260.69 C270.98 (spring) | 11/30 O275.95 H292.46 C291.78 (96% close, 1.72x SOS)
              12/01 H298.15 C296.60 (1.17x) | 12/02 C288.49 (0.80x) | 12/03 O286.63 H288.75 C287.74 (0.55x)
        plan: entry close >292.46 on >=1.3x, stop 275.40, TP1 312.81, TP2 328.14, 1 share.
        geometry: 1.58 ATR stop for R1 1.19 / R2 2.09; $292.46 notional (3.99%), risk $17.06 (0.23%).
  AMKR  close 36.24 (+4.53%) | Wilder RSI 49.3 | ATR 2.76 | SMA20 34.42 / SMA50 41.31
        bars: 11/25 L29.20 C32.02 (spring 1.20x) | 12/01 O36.94 H37.24 C36.95 (0.81x no-demand test)
              12/02 C34.67 (-6.17%, 0.82x SOW) | 12/03 O35.00 H36.78 L34.88 C36.24 (0.60x)
        plan: entry close >37.24 on >=1.3x, stop 34.44, TP1 42.36, TP2 48.31.
        geometry: stop 2.80 (1.01 ATR) R1 1.83 / R2 3.95; 7 shares, $260.68 (3.56%), risk $19.60 (0.27%).
  ACMR  close 45.95 (+1.79%) | Wilder RSI 47.2 | ATR 4.20 | SMA20 45.15 / SMA50 55.55
        bars: 11/25 L35.72 C40.28 (86.9% close, 1.11x spring) | 11/30 H47.23 C45.62 (upthrust)
              12/01 H47.43 C47.23 (94.8%, 1.41x absorbed the upthrust) | 12/02 C45.14 (0.52x)
              12/03 O45.68 H47.24 L45.43 C45.95 (0.71x)
        plan: entry close >47.43 on >=1.2x, stop 41.63, TP1 55.00, TP2 57.83.
        geometry: stop 5.80 (1.38 ATR) R1 1.31 / R2 1.79; 6 shares, $284.58 (3.88%), risk $34.80 (0.47%).
  CRWV  close 54.62 (+4.82%) | Wilder RSI 52.3 | ATR 6.11 | SMA20 48.68 / SMA50 62.31
        bars: 11/25 L37.40 C42.57 (1.12x) | 11/30 O43.16 H48.97 C47.96 (0.90x)
              12/01 H52.59 C51.03 (0.69x) | 12/02 H53.90 C52.11 (0.61x) | 12/03 O52.67 H56.93 C54.62 (0.63x)
        plan: entry close >52.86 on >=1.2x (previous review re-based the trigger to >52.86; price is now
              ABOVE it at 54.62 but volume gate still unmet), stop 45.60, TP1 63.65, TP2 64.33.
        geometry: stop 7.26 (1.19 ATR) R1 1.49 / R2 1.58; 5 shares, $264.30 (3.61%), risk $36.30 (0.50%).
  GDDY  close 98.15 (-4.99%) | Wilder RSI 38.4 | ATR 4.62 | SMA20 107.08 / SMA50 105.74
        bars: 12/02 H104.89 C103.30 (1.45x) | 12/03 O100.93 H101.45 L96.97 C98.15 (1.28x big red)
        No plan armed. Requirement: close >105.74 on >=1.2x. 7.7% away. Structurally broken (below SMA20 too).
  WATCH-ONLY, not actionable: RDDT 97.57 (+0.40%, RSI 42.7) under $100.95 trigger; MKSI 223.27 (RSI 50.7,
        Stoch 92.8, above SMA50 223.16 after +6.08% on 0.76x — swing plan RETIRED 23 Nov, not re-armed);
        MRVL 161.45 (+4.89%, 21% below SMA50 204.79) — bounce, not a setup; GEV 841.39 (4% cap = 0.34 sh, untradeable);
        FBK 49.89 (RSI Wilder ~28, oversold but no structure); BCC 65.02; WTM 2098.68; ITRN 50.41;
        NVDA 150.57 (-0.76%); NVDU 54.76 (2x NVDA decay proxy, never tradable).

DESK HISTORY / DISCIPLINE: the desk's bleed pattern is entering above a level that later fails, and
averaging up. Current bias: SPY rising on falling volume; five consecutive rejection days for breakout
continuations (AMZN failed the 1.3x gate twice, ACMR and AMKR both gave back breakout levels, CRWV lifted
three times on shrinking volume 0.90 -> 0.69 -> 0.61 -> 0.63).
"""
