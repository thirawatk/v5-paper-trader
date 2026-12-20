"""Print the exact DCA decision levels for the 2026-10-30 close (VOO/VXUS)."""

import json

VOO = {"price": 694.81, "atr": 7.62, "sma100": 698.07, "sma200": 670.20, "ema200": 672.21, "high52": 718.47, "range_low": 689.04}
VXUS = {"price": 82.37, "atr": 0.88, "sma100": 85.44, "sma200": 83.42, "ema200": 82.62, "high52": 88.62, "range_low": 81.79}


def levels(name, data):
    price, atr = data["price"], data["atr"]
    print(f"== {name}")
    for label, level in (("SMA100", data["sma100"]), ("SMA200", data["sma200"]), ("EMA200", data["ema200"])):
        print(f"  {label} {level}: {round((price / level - 1) * 100, 2)}%")
    print(f"  drawdown: {round((price / data['high52'] - 1) * 100, 2)}%")
    print(f"  -1 ATR: {round(price - atr, 2)} | -1.5 ATR: {round(price - 1.5 * atr, 2)} | -2 ATR: {round(price - 2 * atr, 2)}")
    print(f"  range low {data['range_low']}: {round((data['range_low'] / price - 1) * 100, 2)}% away = {round((price - data['range_low']) / atr, 2)} ATR")
    print(f"  range low -1 ATR: {round(data['range_low'] - atr, 2)} | -1.5 ATR: {round(data['range_low'] - 1.5 * atr, 2)}")


levels("VOO", VOO)
levels("VXUS", VXUS)
print(json.dumps({"ok": True}))
