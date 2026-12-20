"""Level-distance arithmetic for the Entry Monitor FAST run."""

LEVELS = {
    "SPY distance to gate": (732.71, 699.68),
    "AMZN below 251.12 shelf": (251.12, 237.88),
    "AMZN buy-stop 258.60 above price": (258.60, 237.88),
    "GDDY to SMA50 trigger 105.43": (105.43, 103.87),
    "WTM to trigger 2254.26": (2254.26, 2222.46),
    "OPEN above 3M low 1.09": (1.12, 1.09),
    "ACMR to SMA20 45.03": (45.03, 36.48),
    "CRWV to SMA20 49.38": (49.38, 38.43),
    "NVDA vs bear-watch 145.98": (143.30, 145.98),
    "NVDA to re-arm 171.50": (171.50, 143.30),
    "NVDA above 124.50 low": (143.30, 124.50),
    "FBK to trigger 53.85": (53.85, 52.13),
}

for label, (target, reference) in LEVELS.items():
    print(f"{label}: {(target / reference - 1.0) * 100.0:+.2f}%")

claim_value = 1.135 * 197.77
print(f"ZS claim value: {claim_value:.2f} vs ZS 217.27 → spread {(claim_value / 217.27 - 1.0) * 100.0:+.2f}%")
print(f"VIX move: {(33.04 / 26.36 - 1.0) * 100.0:+.2f}%")
