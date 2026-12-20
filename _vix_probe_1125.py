#!/usr/bin/env python3
"""FAST-mode 21:30 ICT cross-check: live VIX plus distance-to-level for the review's key references."""
import json
import urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0"}

# (label, current price, reference level) — prices from the 21:30 monitor fire
LEVEL_CHECKS = [
    ("SPY vs gate 732.71", 701.93, 732.71),
    ("SPY vs SMA20 743.11", 701.93, 743.11),
    ("AMZN vs inval 251.12", 242.43, 251.12),
    ("AMZN vs ref 246.82", 242.43, 246.82),
    ("AMZN vs trigger 257.74", 242.43, 257.74),
    ("NVDA vs bear 145.98", 143.08, 145.98),
    ("NVDA vs 3M low 124.50", 143.08, 124.50),
    ("ACMR vs 3M low 37.47", 37.27, 37.47),
    ("ACMR vs SMA20 45.07", 37.27, 45.07),
    ("CRWV vs 3M low 39.28", 39.02, 39.28),
    ("CRWV vs retest 51.50", 39.02, 51.50),
    ("GDDY vs SMA50 105.41", 103.07, 105.41),
    ("OPEN vs low 1.09", 1.14, 1.09),
]


def fetch_vix():
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%5EVIX?range=1d&interval=5m"
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=20) as response:
        meta = json.load(response)["chart"]["result"][0]["meta"]
    price = meta.get("regularMarketPrice")
    previous_close = meta.get("chartPreviousClose") or meta.get("previousClose")
    if price is None or previous_close is None:
        raise ValueError("VIX metadata missing price fields")
    return price, previous_close


def main():
    try:
        vix, vix_previous = fetch_vix()
        print(f"VIX {vix:.2f} prev {vix_previous:.2f} ({(vix / vix_previous - 1) * 100:+.2f}%)")
    except Exception as error:  # noqa: BLE001 - probe must still print the level table
        print(f"VIX ERROR {error}")
    for label, price, reference in LEVEL_CHECKS:
        print(f"{label:24s} {(price / reference - 1) * 100:+7.2f}%")


if __name__ == "__main__":
    main()
