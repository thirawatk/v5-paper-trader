"""Gate arithmetic for the 22:30 ICT alert: SPY distance to gate, VIX change."""
SPY_PRICE = 716.70
SPY_GATE = 732.71
VIX_LAST = 26.78
VIX_PRIOR_CLOSE = 28.29

gate_gap_pct = (SPY_PRICE / SPY_GATE - 1) * 100
vix_change_pct = (VIX_LAST / VIX_PRIOR_CLOSE - 1) * 100
print(f"SPY vs gate: {gate_gap_pct:+.2f}%  (gap ${SPY_GATE - SPY_PRICE:.2f})")
print(f"VIX vs 25 Nov close: {vix_change_pct:+.2f}%")
