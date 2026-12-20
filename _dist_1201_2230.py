"""Trigger-distance math for the 01 Dec 2026 22:30 ICT intraday alert."""

TRIGGER_PRICES = {
    "GDDY": 104.43,
    "AMZN": 261.19,
    "CRWV": 48.97,
    "ACMR": 47.23,
    "AMKR": 36.88,
    "FBK": 53.85,
    "BCC": 70.84,
    "RDDT": 100.95,
    "MRVL": 166.60,
    "WTM": 2252.28,
    "ITRN": 49.77,
    "NVDA": 165.05,
}

LIVE_PRICES = {
    "GDDY": 102.96,
    "AMZN": 255.57,
    "CRWV": 50.18,
    "ACMR": 44.25,
    "AMKR": 36.13,
    "FBK": 51.785,
    "BCC": 65.89,
    "RDDT": 97.32,
    "MRVL": 149.70,
    "WTM": 2124.77,
    "ITRN": 46.725,
    "NVDA": 157.82,
    "GOOG": 293.41,
    "OPEN": 1.205,
    "SPY": 736.50,
}


def pct_distance(current: float, target: float) -> float:
    return (target / current - 1) * 100


for symbol, target in TRIGGER_PRICES.items():
    print(f"{symbol:4s} price {LIVE_PRICES[symbol]:>8.2f}  trigger {target:>8.2f}  gap {pct_distance(LIVE_PRICES[symbol], target):+.2f}%")

print()
print(f"GOOG above back-up zone top 292.40: {pct_distance(LIVE_PRICES['GOOG'], 292.40):+.2f}%")
print(f"AMZN vs SMA50 255.22:              {pct_distance(LIVE_PRICES['AMZN'], 255.22):+.2f}%")
print(f"AMZN vs pullback zone top 255.50:  {pct_distance(LIVE_PRICES['AMZN'], 255.50):+.2f}%")
print(f"OPEN above invalidation 1.09:      {pct_distance(LIVE_PRICES['OPEN'], 1.09):+.2f}%")
print(f"SPY vs gate 732.71:                {pct_distance(LIVE_PRICES['SPY'], 732.71):+.2f}%")
print(f"SPY vs SMA20 736.36:               {pct_distance(LIVE_PRICES['SPY'], 736.36):+.2f}%")
print(f"ACMR above ST zone top 40.50:      {pct_distance(LIVE_PRICES['ACMR'], 40.50):+.2f}%")
print(f"CRWV above trigger 48.97:          {pct_distance(LIVE_PRICES['CRWV'], 48.97):+.2f}%")
print(f"CRWV to TP1 51.90:                 {pct_distance(LIVE_PRICES['CRWV'], 51.90):+.2f}%")
