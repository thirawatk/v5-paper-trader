# 📡 Entry Monitor 3-Expert Review — 08 Dec 2026

| Ticker | Verdict | Action | Entry | Stop | TP1 | TP2 | Size |
|---|---|---|---|---|---|---|---|
| **AMZN** | **MODIFIED — armed, un-triggered** | Trigger not met (closed **below** SMA50). Stop **widened** to $247.56, TP1 back to $266.90 | SMA50 reclaim $255.91 → ≤0.63× upper-third bar in **$255.50–259.47**, buy-stop above its high | **$247.56** (0.85 ATR) | **$266.90** | $275.34 | **1** |
| **MNST** | **DISAGREE** (2 of 3 no) | **No entry.** 07 Dec bar was supply at an LVN, not a no-supply test. R1 1.04 on desk's stop | close **≥ $45.75 upper-third on <0.93× + low ≥ $45.40**, *or* no-supply test (low 45.10–45.20, close ≥45.60, vol <0.70×) | $45.06 | $47.33 | — | **0** |
| **ACMR** | **DISAGREE — stays off list** | **No entry.** 1.01× misses the volume gate; not a wide-range SOS bar. Re-entry needs a new Phase A | — | — | — | — | **0** |
| **GOOG** | **AGREE — stay void** | **0 shares.** Cannot be sized at $298.15 under the $293.07 cap; price −5.0% from gate | needs close **> $298.15** on ≥1.3× **and SPY > $732.71** | $285.41 | $312.81 | $328.14 | **0** |

**Session:** 04:30 ICT Tue 08 Dec · last completed US session = **Mon 07 Dec 2026** (verified: 16:31 EST Mon — post-close, no look-ahead).
**Book:** **FLAT (0 positions)** · cash **$7,326.71** · 1% risk unit **$73.27** · 4% single-name cap **$293.07**.
**Regime:** SPY **$721.14 (−0.95%)** — **below the $732.71 gate by −1.58%**, below SMA20 $733.38 by −1.67%, below SMA50 $752.89 by −4.22%. RSIw 42.0, vol 0.63×.

> **Position authority:** `POSITIONS = {}` — 0 positions. The "ZS 15 sh / AMZN 10 sh" lines in the job brief are phantom (AMZN closed 20 Nov, −$22.69 lifecycle). **No position decisions exist this run.**

---

## 🔢 Two of the panel's own proposals fail arithmetic — I reject both

My verification script caught errors in **Expert 2's AMZN stop** and **Expert 1's ACMR targets**. Both are the same class of mistake the skill documents: a level chosen for narrative reasons, not recomputed.

| Proposal | Source | Problem |
|---|---|---|
| AMZN stop → **$254.15** (0.19 ATR) | Exp 2 | R1 improves to 2.68 **only because the stop moved to 0.19 ATR** — inside a $9.94 ATR name's opening noise. Exp 1 independently rejected the 0.37-ATR version as "inside one day of noise." 0.19 ATR is worse. **Rejected.** |
| AMZN TP1 → $260.96 with stop $251.15 | Exp 2 | R1 collapses to **1.02** (p_be **49.4%**) — a coin flip. Exp 2's payload assumed the tight stop; the pair doesn't work. **Rejected as a pair.** |
| ACMR TP1 $42.50 / stop $37.78 | Exp 2 | R1 = **0.47** (p_be **68.2%**) — structurally unprofitable. Removing $45.02 from the target set kills the trade. **Rejected.** |
| MNST stop $44.49 @ entry $46.00 | Exp 3 | R1 **0.88** (p_be **53.2%**) — below 1.0, unprofitable at any win rate. Exp 3's own sizing used $45.60 entry, where it works (1.56); applying it to $46.00 breaks it. **Rejected at $46.00.** |

**Verified correct** (recomputed, not taken on trust): Exp 1's ACMR R2 = **2.40** (I had written 4.26 — that was MNST's number, my briefing error); GOOG $298.15 × 4% cap = **0 shares**; Exp 3's MNST $45.60/$44.49 → R1 1.56 (p_be 39.1%).

---

## 🟠 AMZN — C $255.26 (+0.29%) — MODIFIED, armed but un-triggered

RSIw 48.5 · ATR $9.94 (3.89%) · SMA20 $259.21 / SMA50 $255.91 · 20dH $275.34 / 20dL $235.96
Bars: 25 Nov **L235.96 C244.43** (79.9%, 1.32× spring) · 27 Nov C254.12 (83.0%, 0.57×) · 30 Nov C258.74 (55.9%, 0.96×) · 01 Dec C262.48 (95.9%, 1.20×) · 02 Dec **H267.00** C262.47 (**25.9%**, 1.20×) · 03 Dec C258.78 (62.3%, 0.73×) · 04 Dec C254.52 (30.8%, 0.84×) · 07 Dec **O256.05 H257.84 L254.15 C255.26** (**30.1%, 0.63×**)

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **DISAGREE** | Scorecard **16/40**. "Reclaim SMA50 then a down-bar closing upper-third *inside a band whose floor is below SMA50*" is internal contradiction. Alternative stop $252.33 = 0.37 ATR = inside noise. |
| Wyckoff | **MODIFIED** | Range rotated to **distribution**: $267.00 upthrust, lower highs 260.96→259.43→257.84. But supply is *shortening* — down-bar volume 1.20 → 0.84 → 0.63×. Wants stop at $254.15 and TP1 $260.96 (out of the upthrust wick). |
| Medallion | **DISAGREE** | Entry condition **has not happened**: close $255.26 is −0.25% *below* SMA50 $255.91. And 02 Dec (1.26× at 26% location) is the gate confirming a *seller*, not a buyer. |

**FINAL — AMZN: armed, nothing fires today. One change: widen the stop, don't tighten it.**
All three experts attacked the stop from different directions — Thorp says 0.49 ATR is still too tight (would want ~1.5 ATR, $241.53), Wyckoff wants it tighter at $254.15, Medallion wants 1.0 ATR ($247.56). **Two of three point to wider.** I rule for wider:

- **Stop $251.15 → $247.56** (0.85 ATR). $251.15 sat only $2.70 above the 27 Nov low $248.45 and directly over the 246–249 LVN with no structure beneath it — that is a magnet, not a floor. $247.56 sits *under* both the 24 Nov ($250.53) and 27 Nov ($248.45) lows, which is the level that actually matters.
- **TP1 stays $266.90** (not Exp 2's $260.96). Expanding the stop requires the fuller target: at $256.00/$247.56 → **R1 1.29 (p_be 43.6%)**, R2 2.29. Exp 2's $260.96 with a wider stop gives R1 1.02 — not worth arming.
- **Trigger tightened:** reclaim SMA50 **$255.91**, then a down-bar closing upper-third inside **$255.50–259.47 on ≤0.63×** (not ≤0.70× — 0.70× is *more* volume than 07 Dec's 0.63×, so it isn't a contraction). Buy-stop above that bar's high.
- **Size 1 share** (4% cap binds at 1.14), risk **$8.44 = 0.115%**. A marker, not a position.
- **Invalidation:** close < $247.56, or a SOW close < $252.33 on >1.3× (target $244.43).

---

## 🟡 MNST — C $45.19 (+0.09%) — DISAGREE, no entry

RSIw 55.5 · ATR $1.11 (2.47%) · SMA20 $44.18 / SMA50 $44.72 · 20dH $47.33 / 20dL $41.76
Bars: 01 Dec C42.46 (80%, 0.92×) · 02 Dec C43.67 (79%, 0.86×) · 03 Dec C43.76 (89%, 0.88×) · 04 Dec C45.15 (76%, 0.93×) · 07 Dec **O45.69 H45.92 L45.06 C45.19** (**15.0%**, 0.93×)

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **DISAGREE** | Scorecard **15/40**. R1 1.04 at the SMA50 stop = **p_be 49.0%** — "a break-even system wearing a setup's clothes." 6.4% advance then a 15%-close bar is selling into strength. |
| Wyckoff | **DISAGREE** | Not a no-supply test: **highest volume of the five bars (0.93×), closing at 15% of range, at a fresh LVN $45.95.** That is supply arriving. |
| Medallion | **MODIFIED** | The only genuine pattern — **above both SMAs, RSI 55.5**, the one name not fighting the index. But stop $44.72 sits *exactly on* SMA50 = order-cluster magnet. Wants stop below it, 4 shares. |

**FINAL — MNST: no entry today. It is the best-structured name and still unarmed.**
This is the split verdict of the review and the honest read is: **Wyckoff is right that the bar is supply.** The sequence is decisive — four upper-third closes on 0.86–0.93× is a low-conviction drift, then the *highest* volume of the run (0.93×) prints a bar closing at 15% of its range with the high $45.92 rejected into an LVN. That is not a test; that is an exit.

Medallion's point stands and is worth preserving: MNST is the only candidate above both moving averages, so it goes to the front of the queue — it just hasn't earned an entry.

- **Re-arm conditions** (either): close **≥ $45.75, upper third, on <0.93×** with low ≥ $45.40 → buy-stop above that bar's high, **stop $45.06**, R1 1.41 (p_be 41.4%), **6 shares**, risk $5.64. *Or* a no-supply test: low $45.10–45.20, close ≥ $45.60, range <0.6 ATR, volume <0.70× → same levels.
- **Kill:** close < $45.06 on >0.9× = SOW; stand down to the $44.72 back-up test.
- **Do not use $44.49 at a $46.00 entry** — R1 0.88, unprofitable (verified).

---

## 🔷 ACMR — C $39.70 (−4.61%) — DISAGREE, stays off the active list

RSIw 39.4 · ATR $4.16 (**10.49%**) · SMA20 $45.02 / SMA50 $54.11 · 20dH $53.91 / 20dL $35.72
Bars: 01 Dec C47.23 (95%, 1.54×) · 02 Dec C45.14 (22%, 0.57×) · 03 Dec C45.95 (35%, 0.78×) · 04 Dec C41.62 (**3.0%** — closed exactly on the low, 0.82×) · 07 Dec **O39.53 H39.92 L38.40 C39.70** (**85.5%**, 1.01×)

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **DISAGREE (hard)** | Scorecard **13/40**. A selling climax needs a volume spike; **1.01× is average**. Re-adding a name removed three sessions ago is revenge re-entry. |
| Wyckoff | **DISAGREE** | **One bar is insufficient and this bar isn't even wide** — range 0.37 ATR fails the SOS definition on its first criterion. Needs a no-supply test first (hold ≥$38.40 on *less* than 1.01×). |
| Medallion | **DISAGREE (hard no)** | 1.01× **misses the volume gate**; closing in the upper third *while falling 4.61%* cannot distinguish a reversal from a bounce inside a crash. And ACMR+NVDA are **one factor bet**, not two. |

**FINAL — ACMR: no entry, stays removed.** Unanimous 3/3. The 85.5% close is the first sign of absorption at the low, but on 1.01× volume — no demand surge, and a 0.37-ATR range that fails the SOS bar test on width alone. Price is 11.8% under SMA20 and 26.6% under SMA50, in a cohort (NVDA −5.72% today, CRWV −5.65%) that is one bet.
**Re-entry requires a new Phase A:** hold ≥ $38.40 on volume **<1.01×**, upper-half close, range <0.7 ATR → then a stop-buy above that bar's high. Or a genuine SOS: close > $39.92, upper third, **>1.2×**. Kill: close < $38.40 → next zone $35.72.

---

## 🔵 GOOG — C $283.98 (+0.79%) — AGREE, stays void

RSIw 46.4 · ATR $11.15 (3.93%) · SMA20 $282.62 / SMA50 $307.31 · 20dH $301.62 / 20dL $260.69
Bars: 01 Dec C296.60 (78%, 1.27×) · 02 Dec C288.49 (11%, 0.87×) · 03 Dec C287.74 (70%, 0.58×) · 04 Dec C281.75 (19%, 0.82×) · 07 Dec C283.98 (**19.3%**, 0.68×)

| Expert | Call | Key reason |
|---|---|---|
| Thorp | **AGREE void** | **$298.15 entry × $293.07 cap = 0 shares.** The plan is unsizable under the desk's own rule. Conditions were set in advance and held — good discipline. |
| Wyckoff | **No long** | Phase D failed; failed accumulation rotates to distribution. Two 19% closes on *declining* 0.82→0.68× is seller exhaustion, but that's a setup *for* a spring, not a spring. Bias down to $271. |
| Medallion | **AGREE** | Correctly sized at 0 shares behind three AND-ed conditions. The null is the sound answer. |

**FINAL — GOOG: stay void, 0 shares.** The gate is honest and correctly unsizable. Re-qualification unchanged: close **> $298.15** on **≥1.3×** *and* SPY back above **$732.71**; stop $285.41; TP1 $312.81; TP2 $328.14 → R1 1.15, p_be 46.5%. Still 0 shares at that price under the 4% cap.
**Wyckoff's shorter-horizon read worth carrying:** if price taps the $279.71–280.31 LVN and prints a spring bar (low-wick, close >60%, vol <0.68×), a long back toward $287.50 is legitimate — that zone, not a breakout into the $287.5–289.5 VPOC, is where a trade actually exists.

---

## ⚪ Watch-only — no action

- **RDDT $96.57 (−0.84%, RSIw 42.0):** closed at **3.2% of range** on 1.08× — a lower-third high-volume bar. Failed the $100.95 trigger from 23 points back. No setup.
- **ZS $273.85 (−7.78%, RSIw 63.4):** **−7.78% on 0.66×** — fell 25 points in one session on *light* volume. Owned by ZS Deal Alert (0bf6998c6d4d, fixed 1.135 CRWD claim). No desk action.
- **NVDA $130.87 (−5.72%, RSIw 31.7):** −15.2% below SMA20 $154.29. New swing-low territory, no bid.
- **CRWV $45.23 (−5.65%, RSIw 42.6):** −25% below SMA50 $60.62. Stays retired.
- **MKSI $201.57 (−3.47%):** the monitor's "STOP ZONE" line is **stale** — swing plan RETIRED 23 Nov; a $245 stop would be 21% above price. Ignore it. ATR 7.53% → 4% cap = 1 share.
- **MRVL $146.71 (−3.42%, RSIw 43.1):** −26.8% below SMA50 $200.34. Bounce, not a setup.
- **GEV (~$785):** 4% cap = **0.37 shares → 0**. Untradeable at this price.
- **NVDU:** 2× NVDA decay proxy, ATR ~21% of price. Never a position.
- **OPEN (~$1.11), FBK, BCC, WTM ($2,103 → 0 shares at cap), ITRN:** no gates, no setups.

---

## ⚠️ Data caveats

- **Monitor RSI is a simple average; all RSIs here are Wilder RSI14.** Divergences: GOOG 46.4 vs 51.6 (monitor), ACMR 39.4 vs 43.7, AMZN 48.5 vs 49.3.
- **The monitor's injected block covered only GOOG/ACMR/CRWV** — it did not fire on AMZN, MNST, GDDY or the rest. All prices above are pulled fresh from Yahoo daily bars, not inferred.
- **Monitor's volume figures conflict with mine:** monitor says GOOG vol 0.7× (mine 0.68×, consistent), but ACMR 1.02× (mine 1.01×) — both computed against a 20-day average with slightly different windows. Immaterial to any ruling.
- **GOOG monitor line "Testing psychological support at $280"** — price $283.98 is $3.98 above it; not testing.
- **Sizing reality:** the 4% cap ($293.07) binds before the 1% risk unit on every name. AMZN sizes to 1 share = **0.115%** risk; MNST 6 shares = 0.077%. The 1%/4% policy conflict flagged 24 Nov is still unresolved and caps every plan on this list. Medallion's note is the sharpest framing: at 1 share the P&L is dominated by the spread, so you learn execution mechanics, not edge.
- **Effective independent bets: 2, not 4** — AMZN+GOOG one mega-cap-tech bet; ACMR+NVDA+CRWV one semi-drawdown bet; MNST one staples bet. ACMR and NVDA firing together would be one position double-sized.

---

## Desk conclusion

**Zero entries, zero exits, nothing armed. Book stays flat at $7,326.71.**

**What changed since the 07 Dec review, and why it matters:**

1. **SPY broke further.** $728.08 → **$721.14**, now −1.58% below the $732.71 gate and −4.22% below SMA50, on 0.63× volume. The two-session slide (0.91× → 0.63×, price −1.96%) is a **markdown leg on thinning volume — no capitulation**. Mean-reversion long setups need a volume spike to have fuel; there is none. Every long here is counter-trend in a falling tape.
2. **AMZN closed back *below* SMA50** ($255.26 vs $255.91). The trigger has not fired; the pullback thesis survives, the entry does not exist.
3. **MNST printed its first supply bar** after a low-conviction 6.4% drift — highest volume of the sequence, closing at 15% of range into an LVN. Best structure in the book, still no entry.
4. **ACMR's 85.5% close was on 1.01× volume** — absorption without a demand surge. First real sign of a base in the semis, but one bar in a 10.5%-ATR name is Phase A, and Phase A is not operable.

**No action — waiting on triggers.** Nearest live conditions, in order:
1. **AMZN** — reclaim SMA50 $255.91, then a ≤0.63× upper-third bar in $255.50–259.47 (+0.50% away). Stop $247.56, TP1 $266.90, 1 share.
2. **MNST** — close ≥ $45.75 upper-third on <0.93× with low ≥ $45.40 (+1.24% away). Stop $45.06, 6 shares.
3. **ACMR** — needs a no-supply hold of $38.40 on <1.01× before it re-enters the list.
4. **GOOG** — +5.0% to $298.15 *and* SPY > $732.71. Not close.

**Medallion's warning is the one to keep:** the desk has taken zero entries for several weeks because every candidate fails its gates. In a below-both-MAs, below-average-volume, no-capitulation regime, **flat is the correct answer** — and the pressure to "finally take a trade" is exactly the mechanism that converts a disciplined desk into a data-mined one.

*Paper/planning levels only — no live orders placed by this agent.*
