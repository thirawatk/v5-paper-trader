# Stage-1 → 3 Experts → V5 Signal Sleeve — 2026-12-09

**Bar date:** 2026-12-08 · **Sleeve:** $1,000 · **Risk/name:** 0.5% ($5) · **Orders armed: 0**
**Sleeve state:** flat, $1,023.62 · **Day result: zero-trade (correct outcome, not a failure)**

## 1. Board — all stage-1 signals

| ticker | universe | close | chg% | rsi14 | atr% | sma20 | sma50 | ema200 | dd% | bar_high | bar_low | vol | macd_hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INTU | S&P 500 | 283.00 | +3.37 | 41.1 | 5.2 | 297.51 | 311.22 | 363.74 | −58.5 | 288.31 | 274.98 | 0.85 | +0.78 |
| DOCS | Russell 2000 | 30.16 | +0.20 | 48.7 | 4.0 | 30.44 | 30.97 | 30.26 | −35.5 | 30.54 | 29.57 | 0.77 | +0.05 |

Filters applied: no GOOG/GOOGL pair, no M&A names (neither moved >25%). Both names kept — both are deep-drawdown names as instructed.

## 2. Expert verdicts

### Thorp (edge evaluation)
| ticker | verdict | reasoning |
|---|---|---|
| INTU | NO-TRADE | risk/share 13.48 (4.8%) → 0.37 shares at $5 risk — **un-sizeable**. Counter-trend long under a full bearish stack at −58.5% DD; 1.2R payoff does not compensate. No cost-adjusted edge vs SPY. |
| DOCS | NO-TRADE | Sized fine (4.46 sh, $136.55) but TP1 31.93 must cross sma20 30.44 and sma50 30.97 — round-trip of MA supply. Cost drag ≈1.8% of R; expectancy ≈ −0.06R to +0.04R. Not positive after costs. |

### Wyckoff 2.0
| ticker | verdict | reasoning |
|---|---|---|
| INTU | NO-TRADE | Context = markdown, no reaccumulation base. CLV 0.602 (not upper third), vol 0.85x = **no demand**, range 0.91×ATR. Not an SOS — reflex bounce. ATR 14.59 un-sizeable. |
| DOCS | NO-TRADE | Context = range, hugging ema200 30.26 with sma20/50 overhead. CLV 0.608, vol 0.77x, range 0.81×ATR. Not an SOS — a Creek test **in progress**. Buying a test on contracted volume = buying into supply without proof. |

### Medallion (pattern recognition)
| ticker | verdict | reasoning |
|---|---|---|
| INTU | NO-TRADE | MACD hist +0.78 is a flick inside MACD −14.06. n_eff = 1 (one bar). Volume 0.85x fails to confirm a +3.37% bar — failed breakout on light tape is base-rate. Economic block: un-sizeable at $5. |
| DOCS | NO-TRADE | +0.20% = 0.05 ATR, pure noise. Volume 0.77x = no conviction. TWAP-complex note: both names are de-rating high-multiple growth, correlation ~0.6–0.7, so "two signals" is ~1.7× one factor bet, not 2×. Medallion gate (t>3.0) unreachable with n_eff 1. |

## 3. Consensus

| ticker | Thorp | Wyckoff | Medallion | BUY votes | Final |
|---|---|---|---|---|---|
| INTU | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | **NO-TRADE** |
| DOCS | NO-TRADE | NO-TRADE | NO-TRADE | 0/3 | **NO-TRADE** |

No overrides. All three experts independently converged, and two arrived at the same arithmetic fact I verified: INTU's candle is 13.33 wide on a 14.59 ATR, so a stop below bar low puts risk/share at $13.48 — 2.7× the entire $5 sleeve risk budget. That name is untradeable at this size regardless of chart quality.

## 4. Orders placed

**None.** `orders: []` written to `v5_inject_current.json` (as_of 2026-12-09).

| ticker | buy_stop | stop | TP1 | TP2 | risk $ |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

## 5. Rejects — one reason each

- **INTU** — Un-sizeable: $13.48 risk/share vs $5 budget (0.37 shares), and a 0.85x-volume bounce inside a bearish MA stack offers no edge to justify even the arithmetic.
- **DOCS** — No trigger: 0.77x-volume doji at ema200 with sma20 (30.44) / sma50 (30.97) sitting directly above the buy-stop; not an SOS bar, so no Wyckoff entry exists.

## 6. Falsifiers

No live orders, so nothing to invalidate. Conditions that would re-open each name:

- **INTU** → would need (a) a genuine SOS bar closing in the upper third on ≥1.5x volume, and (b) an ATR contraction that brings risk/share under ~$5, or a larger sleeve. Until both hold, it stays off the board no matter how it bounces.
- **DOCS** → would need a reclaim of sma50 30.97 on expanding volume (Creek break + Back Up), with the entry stop-order above that bar's high. A drift into sma20 without volume is the same no-trade.
- **Watchlist** — MMSI dropped: its 2026-12-07 SOS setup never produced the >87.57 backup test and has aged past the 5-session window. `watchlist_extra.txt` is now empty, so the Entry Monitor scans only its core 18.

---
*Stage-1 board 2026-12-09. Data as presented by the 2-stage monitors; no external fetches used. Sleeve untouched — only the inject file and watchlist were written.*
