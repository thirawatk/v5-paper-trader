"""Pre-compute R multiples / sizing from the scan's own SL and TP2 levels.

Per skill rule 2.3: print breakeven probability p = 1/(1+R1) next to every R multiple.
"""
import json

data = json.load(open("_scan16_bars.json"))
# scan-emitted levels: ticker -> (stop, tp2)
LEVELS = {
    "ENR": (23.73, 28.39), "EPAM": (136.18, 162.57), "CHD": (105.42, 114.91),
    "POOL": (188.37, 220.37), "CAH": (252.51, 278.12), "RYAN": (42.17, 49.57),
    "EXR": (146.87, 159.83), "HAYW": (14.04, 16.72), "LLY": (1273.20, 1440.32),
    "SIGI": (93.52, 104.52),
}
OLD = {
}
RISK_USD = 2500.0 * 0.01

print(f"{'Ticker':<6}{'Px':>9}{'Stop':>9}{'Risk':>7}{'ATRx':>7}{'R1':>7}{'p=1/(1+R1)':>12}{'Sh@1%':>7}{'Notional':>10}")
for ticker, (stop, tp2) in LEVELS.items():
    bar = data[ticker]
    px = bar["last"]["close"]
    atr = bar["atr14"]
    risk = px - stop
    atr_mult = risk / atr if atr else None
    r1 = (tp2 - px) / risk
    breakeven = 1 / (1 + r1)
    shares = int(RISK_USD // risk)
    notional = shares * px
    print(f"{ticker:<6}{px:>9.2f}{stop:>9.2f}{risk:>7.2f}{atr_mult:>7.2f}{r1:>7.2f}{breakeven*100:>11.1f}%{shares:>7}{notional:>10.0f}")
