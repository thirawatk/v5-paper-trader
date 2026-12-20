#!/usr/bin/env python3
"""Verify the expert panel's disputed numbers before synthesis."""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
with open(f"{SCRIPTS}/_bars_1216.json") as handle:
    bars = json.load(handle)

print("=== UAL STOP GEOMETRY ===")
ual = bars["UAL"]
close = ual["last"]["close"]
stop = 106.87
atr = ual["atr14"]
print(f"close {close} stop {stop} distance {close - stop:.2f} = {(close - stop) / atr:.3f} ATR = "
      f"{((close / stop) - 1) * 100:.2f}%")
print(f"11 Dec SOS low {ual['bars_last12'][-3]['low']} — stop is 0.10 below")
print(f"15 Dec low {ual['last']['low']} (higher low vs 11 Dec low)")
print(f"14 Dec upthrust: high 114.00 close 108.84")
print(f"15 Dec closeLoc {ual['close_loc_pct']}%")
print("Sleeve: 0.7354 sh @ 113.83 -> P&L",
      round((close - 113.83) * 0.7354, 2), f"({(close / 113.83 - 1) * 100:+.2f}%)")

print("\n=== AVGO STOP GEOMETRY ===")
avgo = bars["AVGO"]
print(f"close {avgo['last']['close']} stop 329.40 distance "
      f"{avgo['last']['close'] - 329.40:.2f} = {(avgo['last']['close'] - 329.40) / avgo['atr14']:.2f} ATR")
print(f"11 Dec SOS low {avgo['bars_last12'][-3]['low']} — stop is 0.10 below")
print(f"14 Dec high 366.17 close 348.12 closeLoc 0.3%")
print(f"15 Dec high {avgo['last']['high']} low {avgo['last']['low']} close {avgo['last']['close']} closeLoc {avgo['close_loc_pct']}%")
print("Sleeve: 0.2144 sh @ 353.27 -> P&L",
      round((avgo['last']['close'] - 353.27) * 0.2144, 2),
      f"({(avgo['last']['close'] / 353.27 - 1) * 100:+.2f}%)")

print("\n=== THORP R1 CLAIM CHECK (UAL held-to-stop) ===")
# Thorp claimed R1 2.20 for UAL and AVGO; recompute from actual approved levels
for label, entry, stp, tp1 in [("UAL", 113.83, 106.87, 122.18),
                                ("AVGO", 353.27, 329.40, 381.91)]:
    risk = entry - stp
    r1 = (tp1 - entry) / risk
    print(f"{label}: entry {entry} stop {stp} tp1 {tp1} -> risk {risk:.2f} R1 {r1:.2f} "
          f"p_be {100 / (1 + r1):.1f}%")
    print(f"   stop-from-close ATR: UAL/AVGO close basis "
          f"{(bars[label]['last']['close'] - stp) / bars[label]['atr14']:.2f}")

print("\n=== FBK: is the $48.31-$45.88 entry zone valid? ===")
fbk = bars["FBK"]
print(f"FBK close {fbk['last']['close']} -> zone 45.88-48.31 is "
      f"{((45.88 / fbk['last']['close']) - 1) * 100:+.1f}% to {((48.31 / fbk['last']['close']) - 1) * 100:+.1f}% above spot")
print(f"20d low {fbk['low20']} 6m low {fbk['low6m']}")

print("\n=== SPY GATE ===")
spy = bars["SPY"]
print(f"SPY close {spy['last']['close']} gate 732.71 needs "
      f"{(732.71 / spy['last']['close'] - 1) * 100:+.2f}%")
print(f"fresh 6m low {spy['low6m']} RSIw {spy['rsi_wilder']} ATR {spy['atr14']}")

print("\n=== OPEN: 14 vs 15 Dec low ===")
op = bars["OPEN"]
print(f"14 Dec low {op['bars_last12'][-2]['low']} | 15 Dec low {op['last']['low']} "
      f"| 15 Dec close {op['last']['close']} closeLoc {op['close_loc_pct']}%")
print(f"15 Dec vol {op['last']['volume']:,} vs 14 Dec {op['bars_last12'][-2]['volume']:,} "
      f"- ratio {op['last']['volume'] / op['bars_last12'][-2]['volume']:.2f}x")

print("\n=== ITRN ===")
it = bars["ITRN"]
print(f"close {it['last']['close']} closeLoc {it['close_loc_pct']}% vol {it['vol_ratio']}x "
      f"RSIw {it['rsi_wilder']} SMA20 {it['sma20']}")

print("\n=== 4% CAP vs 1% RISK ===")
print(f"risk unit 73.27, cap 293.07 -> sizing at 1% risk needs stop distance = "
      f"{73.27 / 293.07 * 100:.1f}% of notional max")
for t, close_px in [("GEV", 706.16), ("WTM", 1958.93), ("AVGO", 349.95), ("ZS", 258.48)]:
    print(f"  {t:5} price {close_px:9.2f} -> 1 share = {close_px / 293.07:.2f}x the cap")
