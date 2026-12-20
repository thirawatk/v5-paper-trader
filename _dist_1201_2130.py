"""Trigger-distance check for the 01 Dec 2026 21:30 ICT intraday run."""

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

LAST_PRICES = {
    "GDDY": 102.90,
    "AMZN": 252.79,
    "CRWV": 48.35,
    "ACMR": 45.85,
    "AMKR": 36.69,
    "FBK": 52.39,
    "BCC": 66.13,
    "RDDT": 94.92,
    "MRVL": 148.45,
    "WTM": 2143.76,
    "ITRN": 46.13,
    "NVDA": 157.24,
    "GOOG": 293.20,
    "OPEN": 1.18,
}


def pct_distance(current: float, target: float) -> float:
    return (target / current - 1) * 100


for symbol, target in TRIGGER_PRICES.items():
    gap = pct_distance(LAST_PRICES[symbol], target)
    print(f"{symbol}: trigger {target} vs {LAST_PRICES[symbol]} -> {gap:+.2f}%")

print(f"GOOG vs back-up zone top 292.40: {pct_distance(LAST_PRICES['GOOG'], 292.40):+.2f}%")
print(f"GOOG vs SMA20 281.91:           {pct_distance(LAST_PRICES['GOOG'], 281.91):+.2f}%")
print(f"OPEN vs invalidation 1.09:      {pct_distance(LAST_PRICES['OPEN'], 1.09):+.2f}%")
