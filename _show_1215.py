import json

data = json.load(open("_bars_1215.json"))
for ticker, value in data.items():
    if "error" in value:
        print(f"{ticker} ERROR {value['error']}")
        continue
    print(
        f"{ticker:5} {value['last_date']} last={value['last']['close']:.2f} "
        f"chg={value['chg_pct']:+.2f}% RSI={value['rsi_wilder']} "
        f"ATR={value['atr14']} ({value['atr_pct']}%) vol={value['vol_ratio']}x "
        f"loc={value['close_loc_pct']}% S20={value['sma20']} S50={value['sma50']} "
        f"S100={value['sma100']} EMA200={value['ema200']} "
        f"hi6m={value['high6m']} lo6m={value['low6m']} bars={value['bars_used']}"
    )
