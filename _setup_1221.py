#!/usr/bin/env python3
"""Candidate setups for the 21 Dec 2026 04:30 ICT panel: recompute R1 from the
LAST APPROVED entry/stop/TP (never a drifted geometry table), then test every
candidate stop as stop_distance / ATR and print breakeven probability."""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
RISK_UNIT = 73.27
CAP_4PCT = 293.07

with open(f"{SCRIPTS}/_bars_1221.json") as handle:
    bars = json.load(handle)

# (ticker, entry, stop, tp1, tp2, note) — monitor levels for the sections that
# appear in today's report, plus the armed-gate / sleeve levels carried forward.
CANDIDATES = [
    ("FBK", 44.55, 42.54, 46.30, 48.20, "arm gate close>44.55, stop 16Dec low"),
    ("AMZN", 257.78, 239.56, 275.34, 290.00, "monitor dip entry"),
    ("MRVL", 179.65, 158.77, 207.03, 225.00, "SMA50 reclaim gate"),
    ("GEV", 862.28, 776.63, 1052.78, 1100.00, "monitor dip entry"),
    ("MKSI", 208.58, 191.56, 216.40, 229.76, "SMA50 dip (plan retired)"),
    ("ACMR", 38.65, 36.06, 41.58, 43.36, "re-arm gate"),
    ("AMKR", 32.65, 28.94, 36.85, 40.00, "6m low stop"),
    ("GOOG", 275.79, 255.82, 295.77, 319.35, "SMA20 reclaim"),
    ("NVDA", 139.39, 118.25, 175.92, 198.25, "SMA20 reclaim"),
    ("CRWV", 53.14, 44.71, 56.93, 60.00, "SMA50"),
    ("RDDT", 111.83, 94.63, 120.00, 130.00, "SMA50"),
    ("GDDY", 101.44, 94.23, 106.51, 112.00, "SMA20"),
    ("ZS", 268.91, 255.73, 295.77, 320.00, "monitor dip"),
    ("BCC", 55.16, 54.85, 62.76, 69.17, "monitor"),
    ("NVDU", 44.38, 37.40, 47.62, 55.00, "monitor"),
    ("WTM", 1985.31, 1944.90, 2108.05, 2172.28, "monitor"),
    ("ITRN", 51.45, 48.46, 55.43, 58.00, "monitor"),
    ("OPEN", 1.19, 0.92, 1.44, 1.64, "close>1.19 trigger"),
    ("AVGO", 353.27, 329.40, 381.91, 412.94, "sleeve entry (TP1 hit)"),
    ("ON", 71.05, 66.45, 76.57, 82.55, "sleeve entry 19 Dec"),
    ("DXPE", 163.59, 152.34, 177.09, 191.72, "sleeve entry 19 Dec"),
]

print("=== R1 FROM THE APPROVED PLAN LEVELS (breakeven prob printed beside every R) ===")
for ticker, entry, stop, tp1, tp2, note in CANDIDATES:
    row = bars[ticker]
    close = row["last"]["close"]
    atr = row["atr14"]
    risk = entry - stop
    if risk <= 0:
        print(f"{ticker:5} VOID — stop {stop} above entry {entry}")
        continue
    r1 = (tp1 - entry) / risk
    r2 = (tp2 - entry) / risk
    p_be = 100.0 / (1.0 + r1)
    stop_atr = risk / atr
    size = RISK_UNIT / risk
    notional = size * entry
    flags = []
    if r1 < 1.0:
        flags.append("R1<1.0 — structurally unprofitable")
    if stop_atr < 1.0:
        flags.append("stop <1 ATR — clipping inside noise")
    if notional > CAP_4PCT:
        flags.append("4% cap binds")
    print(f"{ticker:5} E{entry:9.2f} S{stop:9.2f} TP1{tp1:9.2f} "
          f"R1={r1:5.2f} p_be={p_be:5.1f}% R2={r2:4.2f} stopATR={stop_atr:4.2f} "
          f"size={size:6.2f}sh ${notional:7.0f} dist={((entry/close-1)*100):+6.2f}% "
          f"| {note} | {'; '.join(flags) if flags else 'geometry ok'}")

print("\n=== WHY THE MONITOR'S FAVOURITES FAIL AT MARKET ===")
for ticker, entry, stop, tp1, tp2, note in [
    ("AMZN", 264.38, 239.56, 275.34, 290.00, "market entry at close"),
    ("GEV", 817.66, 776.63, 1052.78, 1100.00, "market entry at close"),
    ("MKSI", 213.27, 191.56, 216.40, 229.76, "market entry at close"),
    ("MRVL", 175.20, 158.77, 207.03, 225.00, "market entry at close"),
    ("ACMR", 41.53, 36.06, 41.58, 43.36, "market entry at close"),
    ("CRWV", 55.51, 44.71, 56.93, 60.00, "market entry at close"),
    ("GOOG", 278.61, 255.82, 295.77, 319.35, "market entry at close"),
]:
    row = bars[ticker]
    atr = row["atr14"]
    risk = entry - stop
    r1 = (tp1 - entry) / risk
    print(f"{ticker:5} market {entry:9.2f} stop {stop:9.2f} TP1 {tp1:9.2f} "
          f"R1={r1:5.2f} p_be={100/(1+r1):5.1f}% stopATR={risk/atr:4.2f}  ({note})")

print("\n=== BCC PAIR: THE STOP IS 0.13 ATR (INVALID) ===")
row = bars["BCC"]
close = row["last"]["close"]
atr = row["atr14"]
for stop in (54.85, 52.70):
    risk = close - stop
    print(f"BCC close={close:.2f} stop={stop:.2f} risk={risk:.2f} stopATR={risk/atr:.2f} "
          f"R1to62.76={(62.76-close)/risk:.2f}")

print("\n=== FBK GATE LEG CHECK (today's close vs the four legs) ===")
fbk = bars["FBK"]
c = fbk["last"]["close"]
atr = fbk["atr14"]
print(f"FBK close={c:.2f} gate=44.55 dist={((44.55/c-1)*100):+.2f}% ({(44.55-c)/atr:+.2f} ATR)")
print(f"RSI(W)={fbk['rsi_wilder']:.1f} (need >25) vol={fbk['vol_ratio']:.2f}x (need >=1.2x) "
      f"closeLoc={fbk['close_loc_pct']:.1f}% (need >=66.7%)")
print(f"16 Dec low={min(b['low'] for b in fbk['bars_last12'] if b['date']=='2026-12-16'):.2f} "
      f"(spring low / stop)")

print("\n=== SLEEVE POSITIONS vs THEIR STOPS (thorp: stop distance / ATR) ===")
for ticker, entry, shares, stop, tp1, tp2 in [
    ("ON", 71.05, 1.1137, 66.45, 76.57, 82.55),
    ("DXPE", 163.59, 0.4554, 152.34, 177.09, 191.72),
]:
    row = bars[ticker]
    c = row["last"]["close"]
    atr = row["atr14"]
    pnl = (c - entry) * shares
    print(f"{ticker:5} close={c:9.2f} entry={entry:9.2f} sh={shares} P&L=${pnl:+7.2f} "
          f"stop={stop:9.2f} stopATR={(c-stop)/atr:5.2f} "
          f"toTP1={((tp1/c-1)*100):+6.2f}% toTP2={((tp2/c-1)*100):+6.2f}% "
          f"R1={(tp1-entry)/(entry-stop):.2f}")
