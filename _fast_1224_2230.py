"""FAST-mode distance-to-gate arithmetic for the 24 Dec 22:30 ICT monitor print.

Each row is (ticker, spot, expert_gate_price, gate_volume_multiple);
a negative distance means spot already sits above the price gate.
"""

# Expert gates carried from the 24 Dec 04:30 3-expert review.
GATES = [
    ("GOOG", 288.14, 292.66, 1.5),
    ("RDDT", 116.11, 116.43, 1.2),
    ("GDDY", 104.96, 106.85, 1.5),
    ("AMZN", 274.08, 273.38, 1.5),
    ("NVDA", 142.64, 141.72, 1.5),
    ("CRWV", 56.94, 56.26, 1.1),
    ("BCC", 55.48, 56.10, 1.2),
    ("FBK", 44.60, 43.21, 0.9),
    ("ACMR", 37.03, 41.03, 1.2),
    ("AMKR", 30.83, 33.56, 1.4),
    ("MRVL", 162.41, 176.92, 1.2),
    ("MKSI", 193.57, 213.27, 1.5),
]

# OPEN has a two-sided alert band from job 8bde3f598c38.
OPEN_ALERT_BANDS = [("OPEN<=break", 1.18, 1.09), ("OPEN>=reclaim", 1.18, 1.44)]


def distance_to_gate_percent(spot: float, gate: float) -> float:
    """Return signed % from spot to gate (negative = already above the gate)."""
    return (gate / spot - 1.0) * 100.0


def format_direction(gap_percent: float) -> str:
    """Render a signed gap as human-readable position relative to the gate."""
    if gap_percent < 0:
        return f"above gate by {abs(gap_percent):.2f}%"
    return f"{gap_percent:.2f}% below gate"


for ticker, spot, gate, volume_multiple in GATES:
    gap = distance_to_gate_percent(spot, gate)
    print(f"{ticker:6s} spot {spot:>8.2f} gate {gate:>7.2f} "
          f"{format_direction(gap):>24s}  vol gate >= {volume_multiple}x")

for label, spot, level in OPEN_ALERT_BANDS:
    gap = distance_to_gate_percent(spot, level)
    print(f"{label:12s} spot {spot:>6.2f} level {level:>6.2f} "
          f"{format_direction(gap):>24s}")
