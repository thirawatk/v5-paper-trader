"""Position and trigger math for the 21:30 ICT intraday alert (paper book)."""

CASH = 1922.00
ZS = {"shares": 15, "entry": 150.00, "price": 209.92, "trail": 207.14}
AMZN = {"shares": 10, "entry": 259.55, "price": 270.67, "tp1": 274.88,
        "invalidation": 256.68, "hard_stop": 249.33}


def report_position(label, position):
    shares, entry, price = position["shares"], position["entry"], position["price"]
    value = shares * price
    pnl = (price - entry) * shares
    return f"{label}: value ${value:,.2f} | P&L ${pnl:+,.2f} ({(price / entry - 1) * 100:+.1f}%) | {value / EQUITY * 100:.1f}% of equity"


EQUITY = CASH + ZS["shares"] * ZS["price"] + AMZN["shares"] * AMZN["price"]

print(f"Cash ${CASH:,.2f} ({CASH / EQUITY * 100:.1f}%) | Equity ${EQUITY:,.2f}\n")
print(report_position("ZS  ", ZS))
print(report_position("AMZN", AMZN))

trim_shares = 10
runner_shares = ZS["shares"] - trim_shares
print(f"\nZS trim {trim_shares} sh @ {ZS['price']}: proceeds ${trim_shares * ZS['price']:,.2f}, "
      f"realized ${(ZS['price'] - ZS['entry']) * trim_shares:+,.2f}")
print(f"ZS runner {runner_shares} sh @ trail {ZS['trail']}: risk from spot "
      f"${(ZS['price'] - ZS['trail']) * runner_shares:,.2f} ({(ZS['price'] - ZS['trail']) * runner_shares / EQUITY * 100:.2f}% equity)")
print(f"  if runner stops: ${(ZS['trail'] - ZS['entry']) * runner_shares:+,.2f}; "
      f"trim+runner ${(ZS['price'] - ZS['entry']) * trim_shares + (ZS['trail'] - ZS['entry']) * runner_shares:+,.2f}")
print(f"  upside SMA20 {231.69}: +${(231.69 - ZS['price']) * runner_shares:,.2f} | 242.83: +${(242.83 - ZS['price']) * runner_shares:,.2f}")
print(f"  trail distance {(ZS['price'] - ZS['trail']) / ZS['price'] * 100:.2f}%")

print(f"\nAMZN TP1 {AMZN['tp1']} is {(AMZN['tp1'] / AMZN['price'] - 1) * 100:+.2f}% away | "
      f"invalidation {AMZN['invalidation']} {(AMZN['invalidation'] / AMZN['price'] - 1) * 100:+.2f}% | "
      f"hard SL {AMZN['hard_stop']} {(AMZN['hard_stop'] / AMZN['price'] - 1) * 100:+.2f}%")

for label, spot, level in [("BCC dip floor", 77.84, 79.21),
                           ("OPEN buy-stop", 1.93, 2.08),
                           ("FBK zone floor", 57.00, 56.16),
                           ("FBK Path B confirm", 57.00, 57.65),
                           ("GOOG SMA20", 292.35, 318.35),
                           ("CRWV SMA20", 46.71, 61.26)]:
    print(f"{label}: level {level} vs spot {spot} = {(level / spot - 1) * 100:+.1f}%")
