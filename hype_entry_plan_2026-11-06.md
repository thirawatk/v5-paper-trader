# ⚡ HYPE Entry Plan — 10x leverage · 06 Nov 2026

> Hyperliquid perp · mark **$74.40** · daily ATR 7.42% · 11-factor gate **+0.02 (FAILS ±0.50)**
> **Verdict: NO ENTRY AT SPOT.** One trigger is 10x-compatible; two others need ≤4x.

## 1. State

| Item | Value |
|---|---|
| Mark / oracle | $74.40 / $74.45 |
| RSI (1d) | 39.7 |
| SMA20 / SMA50 / SMA100 / SMA200 | $80.57 / $84.19 / $79.13 / **$68.48** |
| ATR14 | **1d $5.52 (7.42%)** · 4h $1.58 (2.13%) |
| 60d range | $72.27 – $98.00 |
| Funding | −0.0028%/8h (≈ −3%/yr — shorts pay longs) |
| OI / 24h vol | 21.5M HYPE / $518.9M |
| 11-factor confluence | **+0.02** — VPQ +1.60, VWAP +1.50, VPOC +0.75 vs CANDLE −1.20, MOM −1.00, OBV −0.70 |

Structure: below SMA20/50/100, above SMA200; lower highs since $98 → $78.05 → $76.69. Four-day base $72.27–$76.69 = compression under supply.

## 2. Leverage math (Hyperliquid isolated)

Liquidation distance ≈ **0.5 / leverage** (maintenance margin = half of initial):

| Leverage | Liq distance | Liq from $74.40 | Max sensible stop |
|---|---|---|---|
| **10x** | 5.0% | $70.68 | **≤ 2.8%** (1.3× 4h ATR) |
| 5x | 10.0% | $66.96 | ≤ 5.6% |
| 4x | 12.5% | $65.10 | ≤ 7.0% |
| 3x | 16.7% | $62.00 | ≤ 9.3% |

⚠️ HYPE's daily ATR is **7.42%** — at 10x, a **0.67 ATR day liquidates you**. Any stop wider than ~2.8% is unreachable at 10x: the exchange closes you before your stop fills.

## 3. Triggers

### B — 4h range reclaim (the only 10x-compatible trade) ✅
- **Trigger**: 4h close **> $76.69** (4h range high) with volume ≥1.3× the 20-bar average
- **Entry**: ~$76.90 · **Stop**: $74.85 (below 4h low $74.36) = **−2.67%** (1.3× 4h ATR)
- **10x**: margin **$401** for 52 HYPE ($4,008 notional) at 1% risk ($107) · liq $73.06 sits **$1.79 below the stop**
- **TP1 $80.57** (SMA20, 1.79R) · **TP2 $84.19** (SMA50, 3.56R) · trail rest
- Gate: the 11-factor score must be **≥ +0.50** at the trigger — currently +0.02

### A — Spring at the 60d low (better R:R, 3–4x only)
- **Trigger**: sweep below **$72.27** then 4h close back above **$73.60**
- **Entry** ~$73.80 · **Stop** $70.90 (−3.9%) · **TP1 $76.69** (1.0R) · **TP2 $80.57** (2.3R)
- 4x: margin $686 for 37 HYPE ($2,744 notional), liq $64.60 — **not valid at 10x** (liq $70.11 is above the stop)

### C — Daily trend reclaim (slowest, 4x)
- **Trigger**: daily close **> $80.57** (SMA20) · Entry ~$80.80 · Stop $76.60 (−5.2%)
- **TP1 $84.19** (1.0R) · **TP2 $88.00** (1.7R) · 4x: margin $514 for 25 HYPE

## 4. Rules
- Isolated margin only, stop order placed **before** entry, never cross-margin at 10x
- Size from the stop, never from "how much margin I can afford": notional = risk$ ÷ stop%
- Invalidation for the whole long idea: daily close **< $68.48** (SMA200) → the uptrend is gone
- No entry while the 11-factor gate is < +0.50 — that is the standing crypto rule

*Plan only, no orders. Prices: Hyperliquid mark, 06 Nov 2026.*
