"""Level arithmetic for the 2026-12-18 21:30 ICT intraday alert."""

FBK_GATE = 44.55
FBK_STOP = 42.54
FBK_TP1 = 46.30
FBK_ATR = 1.32
FBK_PRICE = 44.34

checks = {
    "FBK R1 at gate": (FBK_TP1 - FBK_GATE) / (FBK_GATE - FBK_STOP),
    "FBK p_be": 1 / (1 + (FBK_TP1 - FBK_GATE) / (FBK_GATE - FBK_STOP)),
    "FBK stop ATR": (FBK_GATE - FBK_STOP) / FBK_ATR,
    "FBK % to gate": (FBK_GATE / FBK_PRICE - 1) * 100,
    "GOOG % to gate": (275.90 / 273.18 - 1) * 100,
    "NVDA % to gate": (139.11 / 135.68 - 1) * 100,
    "MRVL % to gate": (179.63 / 174.49 - 1) * 100,
    "GEV % to gate": (817.05 / 807.52 - 1) * 100,
    "CRWV % to gate": (53.09 / 52.85 - 1) * 100,
    "AVGO % above trail": (382.90 / 360.01 - 1) * 100,
    "AVGO % to TP2": (412.94 / 382.90 - 1) * 100,
    "AVGO % above hard stop": (382.90 / 329.40 - 1) * 100,
    "SPY % vs SMA20": (716.13 / 717.52 - 1) * 100,
}

for label, value in checks.items():
    print(f"{label:24s} {value:8.2f}%")
