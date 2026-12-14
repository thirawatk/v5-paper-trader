"""Pre-compute R multiples / sizing from the scan's own SL and TP2 levels.

Per skill rule 2.3: print breakeven probability p = 1/(1+R1) next to every R multiple.
"""
import json

data = json.load(open("_bars_1215.json"))
# scan-emitted levels: ticker -> (stop, tp2)
LEVELS = {
    "KIM": (24.04, 25.88),
    "TGT": (152.32, 176.05),
    "SIGI": (95.20, 106.27),
    "CROX": (133.90, 160.95),
    "OGE": (48.16, 51.92),
    "PSA": (312.44, 339.94),
    "RYAN": (42.61, 50.17),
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
