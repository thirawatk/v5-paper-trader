# Verify the scan covered the universe and why 0 names qualified
import json
d = json.load(open("daily_scan_latest.json"))
print("matched:", d["matched"], "of universe", d["universe"], "| market_rows:", d["market_rows"])
print("candidates returned:", len(d["candidates"]))
for c in d["candidates"]:
    print(f"  {c['ticker']:6} score={c['score']:4.1f} px={c['price']:8.2f} regime={c['regime']:9} rsi={c['rsi']:5.1f} stoch={c['stoch']:5.1f} volx={c['vol_ratio']:.2f} cmf={c['cmf']} macd_h={c['macd_hist']} mfi={c['mfi']} atr={c['atr']} sma20={c['sma20']} sma50={c['sma50']} sma200={c['sma200']}")
