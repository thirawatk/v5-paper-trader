"""Render a self-contained per-ticker brief for the expert panel (OHLCV + indicators)."""
import json

data = json.load(open("_bars_1215.json"))
SCAN = {
    "KIM": 7.5, "TGT": 7.5, "SIGI": 7.25, "CROX": 7.0,
    "OGE": 7.0, "PSA": 7.0, "RYAN": 7.0,
}
# scan-emitted levels (mechanical 2-ATR stop, TP2)
LEVELS = {
    "KIM": (24.04, 25.88), "TGT": (152.32, 176.05), "SIGI": (95.20, 106.27),
    "CROX": (133.90, 160.95), "OGE": (48.16, 51.92), "PSA": (312.44, 339.94),
    "RYAN": (42.61, 50.17),
}

for ticker in ["KIM", "TGT", "SIGI", "CROX", "OGE", "PSA", "RYAN"]:
    b = data[ticker]
    stop, tp2 = LEVELS[ticker]
    px = b["last"]["close"]
    risk = px - stop
    r1 = (tp2 - px) / risk
    bars = "\n".join(
        f"  {bar['date']} O={bar['open']:.2f} H={bar['high']:.2f} L={bar['low']:.2f} "
        f"C={bar['close']:.2f} V={bar['volume']:,}"
        for bar in b["bars_last10"]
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
