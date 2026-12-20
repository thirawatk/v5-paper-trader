#!/usr/bin/env python3
"""FAST-mode math: equity, open risk, and open-high fade for the 22:30 ICT run."""
POSITION_QTY = 5
ENTRY = 259.55
CASH = 6051.65
STOP = 249.33
CLOSE_RULE = 256.68

QUOTES = {  # symbol: (price, prev_close, day_high, day_low)
    "SPY": (729.665, 730.20, 739.90, 729.63),
    "GOOG": (286.375, 279.20, 292.21, 286.26),
    "MKSI": (210.545, 210.65, 219.40, 210.32),
    "GEV": (781.645, 772.22, 806.49, 781.645),
    "AMZN": (268.27, 267.74, 274.00, 268.064),
    "CRWV": (49.07, 47.83, 52.86, 48.96),
    "NVDA": (152.92, 150.96, 158.13, 152.55),
    "AMKR": (35.56, 35.29, 36.88, 35.554),
    "ZS": (210.67, 197.83, 218.07, 201.46),
    "OPEN": (1.29, 1.27, 1.36, 1.28),
}

GATE = 732.71


def main():
    amzn_price = QUOTES["AMZN"][0]
    market_value = POSITION_QTY * amzn_price
    equity = CASH + market_value
    print(f"AMZN mark ${market_value:,.2f} | equity ${equity:,.2f}")
    print(f"open risk to ${STOP}: ${POSITION_QTY * (amzn_price - STOP):,.2f} "
          f"({POSITION_QTY * (amzn_price - STOP) / equity * 100:.2f}% of equity)")
    print(f"open risk to close rule ${CLOSE_RULE}: ${POSITION_QTY * (amzn_price - CLOSE_RULE):,.2f} "
          f"({POSITION_QTY * (amzn_price - CLOSE_RULE) / equity * 100:.2f}%)")
    print(f"AMZN vs entry: {amzn_price / ENTRY - 1:+.2%} | TP1 ${274.88} is {274.88 / amzn_price - 1:+.2%} away")
    print(f"SPY vs gate ${GATE}: {729.665 / GATE - 1:+.2%} | vs day high: {729.665 / 739.90 - 1:+.2%}")
    print()
    for symbol, (price, prev, high, low) in QUOTES.items():
        print(f"{symbol:5} now {price:>9.3f} | {price / prev - 1:+6.2%} day | "
              f"fade from high {price / high - 1:+6.2%} | above low {price / low - 1:+6.2%}")


if __name__ == "__main__":
    main()
