"""Arithmetic audit for the 12 Nov 2026 Thorp panel numbers."""

EQUITY = 7490.55
RISK_UNIT = EQUITY * 0.01


def check(label, entry, stop, target, shares=None):
    risk_per_share = entry - stop
    reward_per_share = target - entry
    r_multiple = reward_per_share / risk_per_share
    line = f"{label:6s} risk/sh={risk_per_share:8.2f} reward/sh={reward_per_share:8.2f} R={r_multiple:5.2f}"
    if shares:
        line += f" | {shares} sh = ${shares * entry:8.2f} ({(shares * entry) / EQUITY * 100:5.1f}% eq), risk ${shares * risk_per_share:7.2f} ({shares * risk_per_share / EQUITY * 100:4.2f}%)"
    else:
        size = int(RISK_UNIT // risk_per_share)
        line += f" | unit buys {size} sh = ${size * entry:8.2f} ({(size * entry) / EQUITY * 100:5.1f}% eq)"
    print(line)


print(f"equity {EQUITY} 1% unit {RISK_UNIT:.2f}")
check("ZS", 193.79, 188.80, 208.40, 5)
print(f"ZS 15 sh 2xATR stop 166.29 risk ${15 * (193.79 - 166.29):.2f} ({(15 * (193.79 - 166.29)) / EQUITY * 100:.2f}%)")
print(f"ZS sell 10 @194.50 gain ${10 * (194.50 - 150.0):.2f}; 5 sh weight {(5 * 193.79) / EQUITY * 100:.1f}%")
check("AMZN", 266.17, 258.19, 275.00, 6)
check("AMZN2", 266.17, 258.19, 285.50)
print(f"AMZN trim4 @269.50 gain ${4 * (269.50 - 259.55):.2f}; 6 sh ${6 * 266.17:.2f} ({(6 * 266.17) / EQUITY * 100:.1f}%); 10 sh risk ${10 * 7.98:.2f} ({10 * 7.98 / EQUITY * 100:.2f}%)")
check("MKSI", 226.00, 197.10, 239.26)
check("GEV", 808.24, 747.00, 859.06)
check("GEV2", 861.31, 797.04, 918.03)
check("FBK", 55.71, 53.25, 57.26)
check("AMKR", 38.62, 36.24, 42.38)
print(f"AMKR half 15 sh ${15 * 38.62:.2f} risk ${15 * 2.38:.2f} ({15 * 2.38 / EQUITY * 100:.2f}%); full 31 sh weight {31 * 38.62 / EQUITY * 100:.1f}%")
check("MRVL", 171.41, 162.50, 202.14)
print(f"MRVL 8 sh ${8 * 171.41:.2f} ({8 * 171.41 / EQUITY * 100:.1f}%); target distance {(202.14 - 168.80) / 168.80 * 100:.1f}%; stop in ATR {8.91 / 18.22:.2f}")
print(f"FBK 30 sh ${30 * 55.71:.2f} ({30 * 55.71 / EQUITY * 100:.1f}%); MKSI vol gate {1.67 / 2.5:.2f}x")
