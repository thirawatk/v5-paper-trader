"""Render a self-contained per-ticker brief for the expert panel (OHLCV + indicators)."""
import json

data = json.load(open("_scan16_bars.json"))
SCAN = {"ENR": 8.0, "EPAM": 8.0, "CHD": 7.75, "POOL": 7.75, "CAH": 7.5, "RYAN": 7.5, "EXR": 7.0, "HAYW": 7.0, "LLY": 7.0, "SIGI": 7.0}

def dummy(): pass
LEVELS = {"ENR": (23.73, 28.39), "EPAM": (136.18, 162.57), "CHD": (105.42, 114.91), "POOL": (188.37, 220.37), "CAH": (252.51, 278.12), "RYAN": (42.17, 49.57), "EXR": (146.87, 159.83), "HAYW": (14.04, 16.72), "LLY": (1273.20, 1440.32), "SIGI": (93.52, 104.52)}
for ticker in ["ENR", "EPAM", "CHD", "POOL", "CAH", "RYAN", "EXR", "HAYW", "LLY", "SIGI"]:
    b = data[ticker]
    stop, tp2 = LEVELS[ticker]
    px = b["last"]["close"]
    risk = px - stop
    r1 = (tp2 - px) / risk
    bars = "\n".join(
        f"  {bar['date']} O={bar['open']:.2f} H={bar['high']:.2f} L={bar['low']:.2f} "
        f"C={bar['close']:.2f} V={bar['volume']:,}"
        for bar in b["bars_last12"]
    )
    print(f"""
### {ticker} | scan score {SCAN[ticker]} | close ${px:.2f} ({b['chg_pct']:+.2f}%) | {b['last_date']}
Indicators (6mo history, Wilder seeded on 127 bars): RSI14 {b['rsi_wilder']}, ATR14 ${b['atr14']} ({b['atr_pct']}%), vol ratio {b['vol_ratio']}x, close location {b['close_loc_pct']}% of bar range.
SMA20 ${b['sma20']} | SMA50 ${b['sma50']} | SMA100 ${b['sma100']} | EMA200 ${b['ema200']}
6mo high ${b['high6m']} | 6mo low ${b['low6m']} | 20d high ${b['high20']} | 20d low ${b['low20']}
Scan-emitted levels (mechanical, to be replaced by structural): stop ${stop:.2f}, TP2 ${tp2:.2f}, scan R1 {r1:.2f}, stop distance {risk/b['atr14']:.2f} ATR
Last 10 daily bars:
{bars}
""")
