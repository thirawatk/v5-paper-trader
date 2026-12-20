#!/usr/bin/env python3
"""Per-name 12-bar tails for the 21 Dec 2026 panel: identify the actual structure
(swing lows/highs, spring/upthrust candidates, volume behavior, prior gates)."""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
BOARD = [
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL", "GEV",
    "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA",
    "ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN", "VLO", "AVGO", "SPY",
]

with open(f"{SCRIPTS}/_bars_1221.json") as handle:
    bars = json.load(handle)

for t in BOARD:
    r = bars[t]
    if "error" in r:
        print(f"### {t} ERROR {r['error']}")
        continue
    print(f"\n### {t}  close={r['last']['close']}  chg={r['chg_pct']}%  "
          f"rsiW={r['rsi_wilder']}  atr={r['atr14']}  vol={r['vol_ratio']}x  "
          f"loc={r['close_loc_pct']}%  low6m={r['low6m']}  high20={r['high20']}  low20={r['low20']}")
    for b in r["bars_last12"]:
        print(f"   {b['date']}  O {b['open']:9.2f}  H {b['high']:9.2f}  L {b['low']:9.2f}  "
              f"C {b['close']:9.2f}  V {b['volume']:>12,}")
