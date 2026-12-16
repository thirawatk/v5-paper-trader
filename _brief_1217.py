import json

data = json.load(open("_bars_1217.json"))
SCAN = {"HAYW": 8.0, "SIGI": 7.25, "AMPH": 7.0, "IPAR": 7.0}
LEVELS = {"HAYW": (13.99, 16.58), "SIGI": (94.55, 105.48), "AMPH": (25.93, 30.66), "IPAR": (120.83, 140.38)}
META = {
    "HAYW": "mcap $3.2B | vol 0.69x | CMF- | sector: pool equipment (consumer discretionary)",
    "SIGI": "mcap $5.9B | vol 1.0x | CMF+ | sector: regional P&C insurance",
    "AMPH": "mcap $1.2B | vol 0.79x | CMF- | sector: generic pharma",
    "IPAR": "mcap $4.1B | vol 1.45x | CMF+ | sector: fragrance/beauty",
}
out = []
for t in ["HAYW", "SIGI", "AMPH", "IPAR"]:
    b = data[t]
    stop, tp2 = LEVELS[t]
    px = b["last"]["close"]
    risk = px - stop
    r1 = (tp2 - px) / risk
    bars = "\n".join(
        f"  {bar['date']} O={bar['open']:.2f} H={bar['high']:.2f} L={bar['low']:.2f} C={bar['close']:.2f} V={bar['volume']:,}"
        for bar in b["bars_last12"]
    )
    block = f"""
### {t} | scan score {SCAN[t]} | close ${px:.2f} ({b['chg_pct']:+.2f}%) | {b['last_date']}
{META[t]}
Indicators (6mo history, {b['bars_used']} bars, Wilder seeded on full history): RSI14 {b['rsi_wilder']}, ATR14 ${b['atr14']} ({b['atr_pct']}%), vol ratio {b['vol_ratio']}x, close location {b['close_loc_pct']}% of bar range.
SMA20 ${b['sma20']} | SMA50 ${b['sma50']} | SMA100 ${b['sma100']} | EMA200 ${b['ema200']}
6mo high ${b['high6m']} | 6mo low ${b['low6m']} | 20d high ${b['high20']} | 20d low ${b['low20']}
Scan-emitted levels (mechanical, to be replaced by structural): stop ${stop:.2f}, TP2 ${tp2:.2f}, scan R1 {r1:.2f}, stop distance {risk/b['atr14']:.2f} ATR
Last 12 daily bars:
{bars}
"""
    out.append(block)
text = "\n".join(out)
open("_brief_1217.txt", "w").write(text)
print(text)
spy = data["SPY"]
print("SPY ctx:", spy["last"]["close"], spy["rsi_wilder"], spy["sma20"], spy["sma50"], spy["ema200"], "6mL", spy["low6m"])
