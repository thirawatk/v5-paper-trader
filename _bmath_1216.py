#!/usr/bin/env python3
"""R-multiple / ATR-distance / breakeven-probability math for the 16 Dec panel."""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
RISK_UNIT = 73.27
CAP_4PCT = 293.07

with open(f"{SCRIPTS}/_bars_1216.json") as handle:
    bars = json.load(handle)


def geometry(label, entry, stop, tp1, tp2, atr, from_close=None):
    risk = entry - stop
    r1 = (tp1 - entry) / risk if risk > 0 else None
    r2 = (tp2 - entry) / risk if risk > 0 else None
    p_be = 1 / (1 + r1) * 100 if r1 else None
    stop_atr = risk / atr if atr else None
    close_atr = (from_close - stop) / atr if (from_close and atr) else None
    size = RISK_UNIT / risk if risk > 0 else None
    print(f"{label:34} entry={entry:9.2f} stop={stop:9.2f} tp1={tp1:9.2f} "
          f"R1={r1:5.2f} p_be={p_be:5.1f}% R2={r2 if r2 else 0:5.2f} "
          f"stopATR={stop_atr:4.2f} closeATR={close_atr if close_atr else 0:4.2f} "
          f"size={size:7.2f}sh cap={size * entry if size else 0:9.0f}")


print("=== GEOMETRY CHECKS ===")
geometry("AVGO sleeve (at fill)", 353.27, 329.40, 381.91, 412.94, 18.62, 349.95)
geometry("UAL sleeve (at fill)", 113.83, 106.87, 122.18, 131.23, 5.11, 108.03)
geometry("FBK reclaim 46.30", 46.30, 42.78, 50.43, 52.14, 1.45, 42.80)
geometry("FBK tighter stop 44.25", 46.30, 44.25, 50.43, 52.14, 1.45, 42.80)
geometry("ACMR re-arm 38.65", 38.75, 36.06, 41.58, 43.36, 3.36, 36.10)
geometry("GEV 730.62", 730.62, 684.66, 850.00, 950.00, 44.52, 706.16)
geometry("GEV 726.59", 726.59, 684.66, 850.00, 950.00, 44.52, 706.16)
geometry("CRWV 45.80", 45.80, 39.97, 56.93, 60.00, 5.13, 41.24)
geometry("OPEN 1.19", 1.19, 0.92, 1.44, 1.64, 0.13, 0.92)

print("\n=== DISTANCE TO TRIGGER (from 15 Dec close) ===")
checks = [
    ("FBK", 46.30, "close > 46.30 (14 Dec high)"),
    ("ACMR", 38.65, "close > 38.65 on 1.2x"),
    ("CRWV", 45.80, "close > SMA20"),
    ("GEV", 726.59, "green close > 726.59"),
    ("GEV", 730.62, "15 Dec high"),
    ("OPEN", 1.19, "close > 1.19 on 1.3x"),
    ("NVDA", 123.54, "close > 14 Dec low 123.54"),
    ("NVDU", 36.12, "15 Dec high (rebound leg)"),
    ("WTM", 1956.11, "15 Dec low / 3m low"),
    ("GOOG", 263.04, "14 Dec close"),
    ("AMZN", 256.49, "14 Dec high"),
    ("ZS", 248.33, "SMA20 support"),
    ("ITRN", 51.79, "15 Dec high / 20d high"),
    ("GPI", 260.48, "15 Dec high"),
    ("RDDT", 101.73, "20d high"),
    ("GDDY", 101.92, "SMA20"),
]
for ticker, level, label in checks:
    close = bars[ticker]["last"]["close"]
    atr = bars[ticker]["atr14"]
    atr_dist = (level - close) / atr
    print(f"{ticker:5} close={close:9.2f} level={level:9.2f} "
          f"dist={((level / close - 1) * 100):+6.2f}%  ({atr_dist:+5.2f} ATR)  {label}")

print("\n=== SPY GATE ===")
spy = bars["SPY"]
print(f"SPY close={spy['last']['close']} RSIw={spy['rsi_wilder']} ATR={spy['atr14']} "
      f"sma20={spy['sma20']} ema200={spy['ema200']} lo6m={spy['low6m']} "
      f"loc={spy['close_loc_pct']} vol={spy['vol_ratio']}")
gate = 732.71
print(f"gate {gate} → needs {((gate / spy['last']['close'] - 1) * 100):+.2f}%")

print("\n=== SLEEVE P&L ===")
for ticker, entry, shares, stop in [("AVGO", 353.27, 0.2144, 329.40),
                                    ("UAL", 113.83, 0.7354, 106.87)]:
    close = bars[ticker]["last"]["close"]
    pnl = (close - entry) * shares
    pct = (close / entry - 1) * 100
    dist_stop = (close - stop) / bars[ticker]["atr14"]
    print(f"{ticker} entry={entry} close={close} shares={shares} "
          f"P&L=${pnl:+.2f} ({pct:+.2f}%) stop_dist={dist_stop:.2f} ATR")
