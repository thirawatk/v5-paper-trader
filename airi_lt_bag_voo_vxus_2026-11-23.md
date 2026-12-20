# 👧 Airi's Long-Term Bag — VOO / VXUS Decision

**Prepared:** 23 Nov 2026 · Horizon **18 years** (Airi b. 2024-12-27 → ~2043) · monthly contributions, custodial, never sold
**Experts:** Thorp (edge/cost), Wyckoff 2.0 (structure), Medallion (base rates) — full transcripts in `cache/delegation/live/deleg_a741015a/`

---

## 1. The call

| Decision | Answer |
|---|---|
| **Split** | **85 / 15 VOO / VXUS** (Thorp 85/15 · Medallion 80/20 — both say 100/0 is what the data supports; the sleeve is regime insurance, not diversification) |
| **Precondition** | Only if you will hold that 15% for 18 years. "A sleeve you'll quit after five losing years is worse than none" |
| **Contribution** | Fixed monthly, identical amount, **blind to price**. No cash reserve, no timing overlay |
| **Better mechanic** | If the year's cash exists in January: **$6k lump each Jan beats monthly 98.6%** of the time (+$14.4k median) |
| **Right now** | **Steady — do not double, do not pause.** RSI 25 inside a markdown is not a bottom |
| **Biggest lever** | Fix the **US-situs wrapper** (estate tax) before the bag passes $60k — worth ~$67k, dwarfing the entire VXUS question |

---

## 2. State at decision (close Fri 20 Nov 2026)

| | Price | RSI(14) | 52w high | Drawdown | 52w low | Position in 52w range |
|---|---|---|---|---|---|---|
| VOO | **$635.54** | 25.1 | $716.20 | **−11.3%** | $580.93 | 40.4% |
| VXUS | **$75.38** | 24.7 | $88.41 | **−14.7%** | $72.19 | 19.7% |

Sample used: 2011-01-28 → 2026-11-20 (15.8 y), daily correlation **0.86**.

---

## 3. What each expert said

### 🔢 Thorp — "VXUS doesn't earn its place on measured terms"

- At 0.86 correlation it is **not a diversifier, it's a relative-value bet**. 20pp of ex-US bought 0.3pp of vol (17.1→16.8); 100pp bought **−0.7pp** (0/100 is *more* volatile than 100/0).
- Price paid: **−1.70pp CAGR**, Sharpe 0.663 → 0.573, **0 of 70 rolling-10y windows won**.
- Costs: VXUS is **taxed twice** (foreign withholding inside the fund + 15% US on distribution) ≈ **0.44%/yr sleeve drag** vs 0.18% for VOO.
- Estate tax is identical for both (US-situs) → it does **not** argue the split either way.
- Verdict: **85/15**, ~1.3pp/yr (≈$5k of $228k) as payment for unhedged single-country risk (US ≈65% of global cap, top-10 ≈40% of VOO). 100/0 if he won't hold the sleeve.

### 📊 Wyckoff — "Steady — neither accelerate nor hold"

- Both indices are in **markdown with no stopping action**: no SC/AR/ST → no Phase B → nothing to spring from.
- VOO sits 40.4% up its 52w range (9.4% above $580.93); VXUS only 19.7% (4.4% above $72.19) — **VXUS is later in markdown, nobody is absorbing supply**.
- RSI ~25 is "oversold *inside* a downtrend, not a Phase C shakeout". Below EMA200 on both.
- No volume data was given, so no VPOC invented; **price-proxy HVN shelf = the 52w lows**.
- Scheduled monthly buying **is** accumulation through markdown — the correct posture. Don't pause, don't double.
- **Confirmation (then accelerate):** VOO weekly close > **$673** (EMA200) with a higher low above $580.93; VXUS weekly close > **$82.40** with a higher low above $72.19.
- **Invalidation:** VOO weekly close < **$580.93**, VXUS < **$72.19** → markdown extension; accelerate only after the break and reclaim.
- Weight of a 3–12 month read in an 18-year plan: **~10%**. The next 12 months are 5.6% of 216 contributions — waiting for 10% lower gains 0.6% of lifetime value, missing a 15% rally costs 0.8%.

### 🧬 Medallion — "Base rates favour buying; ex-US reversion is not measurable"

- US 1928–2026, 18y forward from stressed starts (DD≤−10% ∧ RSI<30, 16 distinct episodes): **median 14.0%/yr vs 10.8% unconditional** (p10 7.1% vs 6.3%; P(<5%) 3.7% vs 4.4%). 15y 14.2% vs 10.8%; 20y 13.7% vs 10.9%. **R² only 0.01–0.03**, ~4 independent 18y windows → directionally supportive, **not a sizing input**.
- **No measurable mean reversion**: variance ratio(10y) = 0.94 (random walk 1.0); annual relative-return autocorr +0.15; cross-country 5y slope 0.00 (n=107), 10y −0.06 (n=38) → **~94% of a decade's relative gap persists**. The "ex-US always loses for 15y" evidence is 1.4 independent windows.
- Ex-US drift −3.5%/yr (t = −1.89, zero drift not rejectable): P(ex-US wins next 15y) = **42% under zero drift, 8% at fitted drift** → call it 10–40%. A narrative, not a signal.
- Rule: **fixed 80/20**, same split every contribution, rebalance annually by directing new money to the lagging sleeve. No timing overlay, no cash reserve.

---

## 4. Allocation arithmetic (15.8y backtest)

| VOO/VXUS | CAGR | Vol | Max DD | Worst rolling 10y | Median rolling 10y | $500/mo × 15y |
|---|---|---|---|---|---|---|
| 100/0 | **11.33%** | 17.1% | −34.3% | +9.5% | +11.4% | $228,217 |
| 85/15 | 10.05% | 16.9% | ≈−34.2% | +7.3% | +10.1% | ≈$224,000 |
| 80/20 | 9.63% | 16.8% | −34.1% | +7.7% | +9.6% | $221,725 |
| 70/30 | 8.78% | 16.8% | −34.1% | +6.8% | +8.7% | $217,590 |
| 60/40 | 7.92% | 16.8% | −34.1% | +5.9% | +7.8% | $212,624 |
| 0/100 | 2.72% | 17.8% | **−39.9%** | +0.4% | +2.2% | $125,840 |

**Sharpe:** 100/0 0.663 → 85/15 0.596 → 80/20 0.573 → 0/100 0.153.
The sleeve bought **zero drawdown relief** (max DD −34.1% vs −34.3%) and **zero vol relief** at 20 points.

**18-year projection at $500/mo** (at each mix's own CAGR): 100/0 **$328,506** · 85/15 ≈$322k · 80/20 $275,169 — wait, 80/20 in the 15.8y run is 9.63% → $275,169; 70/30 $252,115; 60/40 $230,942; 0/100 $138,691.
**At $1,000/mo:** 100/0 ≈$700k vs 70/30 ≈$523k — the allocation gap is worth **~$177k** over 18 years (this is the decision that matters, not entry timing).

---

## 5. Contribution mechanics (Medallion, 957 rolling 18y starts, ~4.4 independent)

| Method | Median terminal ($500/mo, $108k contributed) | P(beats steady) |
|---|---|---|
| Steady monthly (baseline) | **$334,348** (p10 $193k / p90 $532k) | — |
| **$6k lump every January** | $347,430 (+$14.4k) | **98.6%** |
| Front-load 12 months now | $369,312 (median +$1.5k vs steady, p10 −$3.6k) | 70.1% |
| Wait 12 months in T-bills | $308,585 (−$25.4k) | **0.8%** |
| Lump-sum the lot (unavailable) | 2.3× DCA | 99.7% |

A 10%-cheaper entry lifts the median terminal ~41% ($472k vs $334k) — **but start state explains only 3% of variance** (p90/p10 = 2.75×). It shifts the centre, not the odds.

---

## 6. Wrapper / tax — the item that dwarfs the VXUS debate

| Issue | Effect | Action |
|---|---|---|
| **US estate tax on US-situs assets** (VOO/VXUS are US-domiciled) | $60k exemption for a non-resident alien, up to **40%** above it → ≈**$67k** on a $228k bag | Cross $60k in ~7 years at $500/mo. **Restructure to Irish-domiciled UCITS (VWRA / VUAA) before then** |
| Dividend withholding | 30% default, 15% with W-8BEN on US ETFs · 15% at fund level for UCITS | File W-8BEN now; UCITS halves the drag |
| VXUS double taxation | ≈0.44%/yr vs 0.18% for VOO | Another reason the ex-US sleeve is expensive in this wrapper |
| USD/THB | Unhedged on the whole bag | Accepted — the bag's currency is effectively USD |

---

## 7. Falsifiers — check by 2031

1. **VXUS wins ≥2 rolling 10-year windows** → regime change, not structure → raise to 80/20.
2. **Restructure to UCITS happens** → re-run net of costs; the double tax is the only large quantified cost in this decision.
3. **US-situs holdings stay >$60k** → the 40% estate tail dwarfs everything else → fix the wrapper first.
4. **VOO top-10 weight >45%** → concentration risk rises further; consider trimming the US sleeve, not adding to ex-US.
5. **You would abandon the 15% after five losing years** → take 0% now (Thorp's rule).

---

## 8. Do not

- Do not pause contributions waiting for a lower price (−7.6% expected cost).
- Do not double up because RSI is 25 — no Phase B, no spring, nothing confirmed (Wyckoff).
- Do not raise VXUS to 30–40% on the "cheap ex-US" story: 94% of a decade's relative gap persists, and the reversion probability is 10–40% with t < 2.
- Do not treat the VXUS sleeve as drawdown insurance — it never provided any.

## 9. Caveats
- ~4 independent US 18-year windows; 1.4 for US-vs-ex-US; one USD-hegemony regime.
- Nothing here clears a t > 3 bar.
- 15.8y of data is a US mega-cap bull; the backtest is evidence, not prophecy.

*Generated 23 Nov 2026 · plan only, no orders placed.*
