"""Compute distance-to-gate figures for the 17 Nov 20:30 ICT FAST alert table."""
TICKERS = {
    "GDDY": (112.22, 111.82),
    "ZS": (190.84, 184.63),
    "AMZN": (257.75, 256.68),
    "FBK": (54.04, 56.04),
    "GOOG": (281.26, 297.94),
    "RDDT": (92.87, 115.41),
    "BCC": (66.37, 74.27),
    "MRVL": (145.36, 190.16),
    "GEV": (763.57, 861.31),
    "MKSI": (204.38, 235.60),
    "OPEN": (1.13, 1.43),
    "ACMR": (44.00, 53.91),
    "AMKR": (34.05, 38.62),
    "CRWV": (49.88, 58.56),
    "WTM": (2259.23, 2300.00),
    "ITRN": (46.26, 51.45),
}

EQUITY = 7362.10
POSITIONS = {"ZS": (15, 150.00), "AMZN": (10, 259.55)}
CASH = 1922.00

for ticker, (price, gate) in TICKERS.items():
    print(f"{ticker:5s} px={price:9.2f} gate={gate:9.2f} dist={(gate / price - 1) * 100:+6.2f}%")

print("---")
for ticker, (shares, entry) in POSITIONS.items():
    print(ticker, "unrealized/share", round(entry, 2))
    print(f"  size_pct={shares * ({'ZS': 190.84, 'AMZN': 257.75}[ticker]) / EQUITY * 100:.1f}%")

zs_value = 15 * 190.84
amzn_value = 10 * 257.75
print(f"ZS value {zs_value:.2f} pnl {zs_value - 2250:.2f} ({(zs_value / 2250 - 1) * 100:+.2f}%)")
print(f"AMZN value {amzn_value:.2f} pnl {amzn_value - 2595.55:.2f} ({(amzn_value / 2595.55 - 1) * 100:+.2f}%)")
print(f"equity {zs_value + amzn_value + CASH:.2f}  risk_1pct {(zs_value + amzn_value + CASH) * 0.01:.2f}")
print(f"ZS runner risk {5 * (190.84 - 181.40):.2f} = {5 * (190.84 - 181.40) / EQUITY * 100:.2f}%")
print(f"AMZN residual risk {5 * (257.75 - 249.33):.2f} = {5 * (257.75 - 249.33) / EQUITY * 100:.2f}%")
print(f"ZS trim10 realized {10 * (190.84 - 150):.2f}; AMZN trim5 realized {5 * (257.75 - 259.55):.2f}")
print(f"cash after both {CASH + 10 * 190.84 + 5 * 257.75:.2f} = {(CASH + 10 * 190.84 + 5 * 257.75) / EQUITY * 100:.1f}%")
print(f"WTM 1sh weight {2259.23 / EQUITY * 100:.1f}%")
print(f"GDDY R:R monitor printed: stop 99.71 tp 114.33 -> {(114.33 - 112.22) / (112.22 - 99.71):.2f}:1")
print(f"GDDY realistic: entry 112.03 stop 104.78 tp1 116.00 -> {(116.00 - 112.03) / (112.03 - 104.78):.2f}:1")
print(f"ZS tp1 dist {(203 / 190.84 - 1) * 100:+.2f}%  tp2 dist {(221.5 / 190.84 - 1) * 100:+.2f}%")
print(f"ZS stop dist {(181.40 / 190.84 - 1) * 100:+.2f}%  close-rule dist {(184.63 / 190.84 - 1) * 100:+.2f}%")
