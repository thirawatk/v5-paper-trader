import json

data = json.load(open("_bars_1217.json"))
for t in ["HAYW", "SIGI", "AMPH", "IPAR", "SPY"]:
    b = data[t]
    if "error" in b:
        print(t, "ERROR", b["error"])
        continue
    print(
        t,
        "close", b["last"]["close"],
        "chg", b["chg_pct"],
        "rsi", b["rsi_wilder"],
        "atr", b["atr14"], b["atr_pct"],
        "vol", b["vol_ratio"],
        "closeloc", b["close_loc_pct"],
    )
    print("  sma20", b["sma20"], "sma50", b["sma50"], "sma100", b["sma100"], "ema200", b["ema200"])
    print("  6mH", b["high6m"], "6mL", b["low6m"], "20dH", b["high20"], "20dL", b["low20"], "bars", b["bars_used"], "last_date", b["last_date"])
