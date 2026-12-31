# LT DCA REVIEW — Fri 01 Jan 2027 (04:30 ICT)

## 📋 Summary Table

| Ticker | Price | Chg | RSI | Drawdown | EMA200 | SMA50 | SMA100 | ATR | Verdict | Tranche | Scale-in zone |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VOO | $665.01 | -0.87% | 60.7* | -7.4% | $670.28 | $676.42 | $691.42 | $9.30 | WAIT | 0% now | reclaim > $676.42 → 50% |
| VXUS | $77.28 | -0.38% | 44.8 | -12.8% | $81.88 | $80.15 | $83.19 | $0.89 | WAIT | 0% now | reclaim > $80.15 → 25% |

\* VOO RSI is unreliable — see data-integrity note below.

## ⚠️ Data Integrity Flag

VOO RSI printed 52.4 → 60.7 while price fell -0.87%. Wilder RSI cannot rise that far on a down move; this is a seed/window artifact (skill §2.5). **Do not size off the VOO RSI reading.** All three experts flagged it independently.

## 🅰️ Expert 1 — Thorp Edge Evaluation

| Check | Finding |
|---|---|
| Edge | None — DCA timing is variance reduction, not alpha |
| Scorecard | 13/40 → mechanise, don't time |
| VOO distance to EMA200 | +0.79% (0.57 ATR) — bearish label is a hair-trigger, not a discount |
| VXUS distance to EMA200 | +5.95% (5.17 ATR) — genuinely stretched |
| Thai-investor friction | IBKR commission negligible ($1–1.70); THB→USD FX 0.05–0.2% each way is the real cost |

Partner-leaning: VOO **ADD 50%**, VXUS **ADD 100%**.

## 🅱️ Expert 2 — Wyckoff 2.0 Structure

| Check | Finding |
|---|---|
| VOO context | Trend, not range. Lost EMA200 ($670.28); MA stack bearish. Weakness, **not a spring** |
| VXUS context | Late markdown, -12.8%; RSI lift-off off 35.1 = accumulation *candidate*, no SOS bar yet |
| VOO trigger | Daily SOS close > **$676.42** (SMA50); invalidation soft proxy ~$655 |
| VXUS trigger | Daily SOS close > **$80.15** (SMA50); invalidation ~$74–75 (needs candle data) |
| Data gap | No volume profile/order book available — cannot confirm HVN/VPOC. Needs 6-mo daily OHLCV |

Both **WAIT (0%)** until a reclaim bar prints.

## 🅲 Expert 3 — Medallion Pattern Recognition

| Check | Finding |
|---|---|
| VOO false-signal risk | **High** — 1 day, 1 name, generic "below SMA100" rule = multiple-testing noise |
| VXUS false-signal risk | **High** — same, plus VXUS inception 2011 (would splice VEA/EFA) |
| Effective N | ~1.2–1.4 — VOO/VXUS correlated to global beta, not two bets |
| Required before acting | 20y daily history, forward 3/6/12m returns bucketed by drawdown, t-stat > 3.0, OOS split |
| Verdict | Does not clear the Medallion bar — mechanical tranche only |

Both **WAIT**.

## 🎯 Synthesis — ONE Verdict Per Ticker

**VOO — WAIT (0% now)**
- 2 of 3 experts say wait; the one ADD leans on a discount that isn't there (-7.4% is shallow, 0.57 ATR from EMA200).
- Scale-in: pull the next tranche forward only on a daily close **above $676.42** (SMA50 reclaim) → 50% of a normal tranche. Full tranche only on a back-up test holding above that level.
- Deeper-add on a real flush: **$655** (~1 ATR lower) or -10% (**$646.60**).
- Invalidated if price recovers and closes above **$691.42** (SMA100) without a new low.

**VXUS — WAIT (0% now)**
- Deepest dislocation (-12.8%, 5.17 ATR below EMA200) but still below every MA with no SOS bar; buying here is anticipating the spring.
- Scale-in: daily close **above $80.15** (SMA50) → 25% of a normal tranche; then 50% on a successful back-up test.
- Deeper-add: **$76.40** (-1 ATR).
- Invalidated if price closes above **$81.88** (EMA200) or bounces +3 ATR to ~$80 without a new low.

## 💵 Allocation Math (85/15 — applies to every tranche)

Every tranche split, regardless of which leg triggers:
- **VOO leg = 85%** · **VXUS leg = 15%**
- On a $1,000 contribution: VOO $850 / VXUS $150
- On a $3,000 tranche: VOO $2,550 / VXUS $450

Each leg runs its **own ladder and its own trigger** — a VXUS signal never justifies size on VOO, and vice versa.
The 15% VXUS sleeve is **insurance locked for 10 years** — not reduced or removed for underperformance. Only a structural change (wrapper, tax, mandate) or the 10-year review may alter the split.

## 🔁 Mechanical DCA

Monthly DCA continues unchanged whether or not either trigger fires. Triggers only pull the **next** tranche forward — they never add size beyond the scheduled contribution.

## 📌 Bottom Line

Neither ticker has printed a Wyckoff entry trigger; both are still below their 50/100/200-day MAs and both fired on drawdown labels, not on structure. Two of three experts rate the signal as noise-tier. **Hold the schedule, arm the two reclaim levels, and let the market prove itself.**
