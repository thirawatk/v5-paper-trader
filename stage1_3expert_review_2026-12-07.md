# Stage-1 3-Expert Review — 2026-12-07

**Board:** 9 stage-1 signals (bar date 2026-12-04), 2-stage monitors.
**Sleeve:** $1,000 (state capital $1,023.62), 0.5% risk/name ($5), max 3 orders.
**Result:** 0 orders armed. MNST was the sole BUY vote (1-of-3) — below the 2-of-3 gate.

## 1. Board

| Ticker | Universe | Close | Chg % | RSI14 | ATR% | SMA20 | SMA50 | EMA200 | DD % | Bar high | Bar low | Vol ratio | MACD hist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WRLD | Russell 2000 | 128.11 | +3.51 | 35.2 | 4.8 | 135.36 | 156.54 | 163.01 | -43.7 | 131.00 | 125.64 | 0.81 | +0.15 |
| ENVA | Russell 2000 | 165.81 | +3.08 | 46.2 | 3.8 | 166.98 | 172.16 | 180.78 | -38.0 | 166.62 | 162.02 | 1.01 | +0.13 |
| WLY | Russell 2000 | 47.16 | +0.81 | 40.7 | 3.2 | 48.39 | 49.78 | 46.39 | -17.9 | 47.87 | 46.76 | 0.94 | +0.03 |
| PM | S&P 500 | 190.62 | +1.37 | 49.3 | 2.7 | 189.82 | 195.61 | 184.94 | -11.1 | 192.84 | 189.13 | 0.76 | +0.57 |
| MCO | S&P 500 | 491.57 | +1.51 | 52.3 | 2.4 | 491.68 | 481.66 | 478.14 | -10.1 | 496.55 | 489.42 | 0.72 | +0.21 |
| EQIX | S&P 500 | 1014.52 | -0.23 | 50.8 | 3.1 | 1019.62 | 1011.94 | 1001.01 | -10.1 | 1015.20 | 1001.95 | 0.61 | +1.53 |
| MNST | S&P 500 | 45.15 | +3.18 | 55.0 | 2.6 | 44.21 | 44.68 | 43.22 | -10.0 | 45.49 | 44.07 | 0.93 | +0.18 |
| MEDP | Russell 2000 | 638.37 | +1.62 | 51.9 | 3.1 | 637.07 | 635.20 | 568.76 | -8.0 | 639.06 | 621.60 | 1.11 | +0.16 |
| BIO | S&P 500 | 370.09 | +0.98 | 51.4 | 3.3 | 369.45 | 369.37 | 337.26 | -6.6 | 371.27 | 364.14 | 0.41 | +0.37 |

Bar close location `loc = (close − bar_low)/(bar_high − bar_low)`:

| Ticker | loc | Bar range / ATR |
|---|---|---|
| WRLD | 0.46 | 0.87 |
| ENVA | 0.82 | 0.74 |
| WLY | 0.36 | 0.73 |
| PM | 0.40 | 0.71 |
| MCO | 0.30 | 0.59 |
| EQIX | 0.95 | 0.43 |
| MNST | 0.76 | 1.20 |
| MEDP | 0.96 | 0.87 |
| BIO | 0.83 | 0.58 |

## 2. Expert verdicts

### Thorp — edge evaluation (1 BUY / 8 NO-TRADE)

| Ticker | Verdict | Reason |
|---|---|---|
| WRLD | NO-TRADE | Short-cover pop into heavy downtrend, below all MAs, -43.7% DD — no structural buyer |
| ENVA | NO-TRADE | Below all MAs, mid-range bounce, 2.85% stop on a $167 laggard |
| WLY | NO-TRADE | 0.25σ drift, no momentum, below 20/50 SMA |
| PM | NO-TRADE | Above EMA200 but below 50SMA; closed 1.8% under bar high, weak trigger |
| MCO | NO-TRADE | Buy stop above 52w-high zone, stop 1.47% = 0.6×ATR (coin-flip stop-out) |
| EQIX | NO-TRADE | Doji, vol 0.61, TP1 +1.65% inside a 3.1% ATR = target in the noise |
| MNST | **BUY** | Stacked 20>50>EMA200, +2.1% over SMA20, 1.2σ impulse, 1.6×ATR stop gives room, 0.06R friction drag |
| MEDP | NO-TRADE | Trend fine (+12.2% vs EMA200) but stop 0.88×ATR = noise kill |
| BIO | NO-TRADE | Flat coil on 0.41 vol, no impulse, no catalyst |

### Wyckoff 2.0 (0 BUY / 9 NO-TRADE)

| Ticker | Verdict | Reason (close location) |
|---|---|---|
| WRLD | NO-TRADE | Markdown, bounce closes mid-range (0.46) on 0.81x — no demand |
| ENVA | NO-TRADE | Below all MAs; loc 0.82 but narrow 0.74 ATR on 1.01x — no conviction |
| WLY | NO-TRADE | Lower highs into sma20/50 creek, 0.73 ATR, 0.94x — shortening of thrust |
| PM | NO-TRADE | Reclaim of sma20 but loc 0.40 on 0.76x — drift into 195.6 supply |
| MCO | NO-TRADE | loc 0.30 on 0.72x into a 486–497 shelf — absorption absent |
| EQIX | NO-TRADE | Wide bar on 0.61x with a down close, 0.43 ATR — no thrust |
| MNST | NO-TRADE | Best structure (above all MAs, 1.20 ATR, loc 0.76) but 0.93x volume fails the SOS gate |
| MEDP | NO-TRADE | loc 0.96, 1.11x — closest to SOS, but bar high 639 sits under 640–694 supply |
| BIO | NO-TRADE | 0.41x volume crushes the rally — shortening of thrust at the MAs |

### Medallion (0 BUY / 9 NO-TRADE)

| Ticker | Verdict | Reason (loc) |
|---|---|---|
| WRLD | NO-TRADE | 0.46 loc, -43.7% DD, vol 0.81 — no demand, wrong side of mean-reversion line |
| ENVA | NO-TRADE | Gate passes but vol 1.01 — no conviction, 1-share fill |
| WLY | NO-TRADE | Lower-third close 0.36, vol 0.94 — overhead supply |
| PM | NO-TRADE | loc 0.40, vol 0.76 — volume shrinking into the move |
| MCO | NO-TRADE | loc 0.30, vol 0.72 — distribution, not accumulation |
| EQIX | NO-TRADE | Highest loc 0.95 but vol 0.61 and risk $13.40/share > $5 — unfundable |
| MNST | NO-TRADE | Cleanest structure but vol 0.93 < 1.0, single untested bar — watch only |
| MEDP | NO-TRADE | Gate passes (loc 0.96, 1.11x) but $17.61/share — unfundable at $5 risk |
| BIO | NO-TRADE | vol 0.41 — gate fails on participation |

Effective independent bets: 0, not 9. The board collapses to three complexes — Russell-2000
small/mid cyclicals (WRLD+ENVA+WLY+MEDP), rate-sensitive REIT (EQIX), consumer staples
(PM+MNST).

## 3. Consensus

| Ticker | Thorp | Wyckoff | Medallion | Votes BUY | Final | Override / reason |
|---|---|---|---|---|---|---|
| WRLD | NO | NO | NO | 0/3 | NO-TRADE | — |
| ENVA | NO | NO | NO | 0/3 | NO-TRADE | — |
| WLY | NO | NO | NO | 0/3 | NO-TRADE | — |
| PM | NO | NO | NO | 0/3 | NO-TRADE | — |
| MCO | NO | NO | NO | 0/3 | NO-TRADE | — |
| EQIX | NO | NO | NO | 0/3 | NO-TRADE | — |
| MNST | **BUY** | NO | NO | 1/3 | NO-TRADE (below 2/3 gate) | No override applied — the two dissents are both volume-gate failures (0.93x < 1.0) |
| MEDP | NO | NO | NO | 0/3 | NO-TRADE | — |
| BIO | NO | NO | NO | 0/3 | NO-TRADE | — |

No expert was overridden. The Thorp BUY on MNST is structurally sound (R1 = 1.2,
breakeven win rate 45.5%) but its trigger bar printed on **0.93x volume** — a rally that
did not carry participation. Wyckoff called it one good-volume bar short of a valid SOS;
Medallion called it a single untested bar at n_eff = 1. Both dissents are on the same
factual ground, so the panel is effectively unanimous on the read: wait for volume.

## 4. Orders placed

**None.** `orders` array is empty. Sleeve carries cash at $1,023.62.

Reference geometry had MNST cleared (not armed):

| Ticker | Buy stop | Stop | R/share | R % | TP1 | TP2 | Breakeven WR | Shares @ $5 |
|---|---|---|---|---|---|---|---|---|
| MNST (not armed) | 45.54 | 43.97 | 1.57 | 3.45 | 47.42 | 49.46 | 45.5% | 3.18 |

## 5. Rejects — one reason each

| Ticker | Reason |
|---|---|
| WRLD | Counter-trend shockout in a -43.7% markdown, closes mid-range on 0.81x — no demand |
| ENVA | Below all MAs, 0.74 ATR narrow bar on 1.01x — no conviction |
| WLY | Lower highs into sma20/sma50 creek, loc 0.36 — shortening of thrust |
| PM | Closed at 0.40 of range on 0.76x — weak-volume drift into 195.6 supply |
| MCO | loc 0.30 on 0.72x = distribution; stop only 0.6×ATR |
| EQIX | 0.61x volume, doji close, TP1 inside ATR noise; $13.40 R/share unfundable at $5 |
| MNST | Only BUY vote of three; trigger bar volume 0.93x failed both dissenting panels |
| MEDP | Demand present (0.96 loc, 1.11x) but bar high sits under 640–694 supply; $17.61 R/share unfundable |
| BIO | 0.41x volume crushes the rally — no participation whatsoever |

## 6. Falsifiers — what would invalidate the (nonexistent) live orders / arm the next board

- **MNST**: a re-trigger bar closing above 45.49 on **≥1.2x volume** with loc > 0.66 would
  flip Wyckoff and make it 2-of-3 — then arm at 45.54 / 43.97 per the geometry above.
  A close back under SMA20 (44.21) or any bar closing in the lower third kills it.
- **MEDP**: bar high must clear the 640–694 supply shelf on expanding volume; also needs a
  price level where risk/share ≤ $5 at 3+ shares — currently unfundable in this sleeve.
- **Board-wide**: all nine names are single-bar reads at n_eff = 1. Any verdict reverses on
  the next bar that contradicts the close location.
- **Sleeve-level**: a zero-order day is a valid result — no padding will be added.
