#!/usr/bin/env python3
"""Sleeve state, pairwise correlations, and distance-to-trigger scan for 16 Dec."""
import json
import math

SCRIPTS = "/root/.hermes/profiles/trader/scripts"

with open(f"{SCRIPTS}/_bars_1216.json") as handle:
    bars = json.load(handle)
with open(f"{SCRIPTS}/v5_paper_state_x.json") as handle:
    sleeve = json.load(handle)

print("=== SLEEVE STATE ===")
print(json.dumps(sleeve, indent=1)[:2500])

print("\n=== CORRELATIONS (10-session returns) ===")


def pearson(left, right):
    n = len(left)
    mean_l = sum(left) / n
    mean_r = sum(right) / n
    cov = sum((a - mean_l) * (b - mean_r) for a, b in zip(left, right))
    var_l = sum((a - mean_l) ** 2 for a in left)
    var_r = sum((b - mean_r) ** 2 for b in right)
    if var_l <= 0 or var_r <= 0:
        return 0.0
    return cov / math.sqrt(var_l * var_r)


spy = bars["SPY"]["ret10"]
for ticker, row in bars.items():
    if "error" in row or ticker == "SPY":
        continue
    print(f"SPY~{ticker:5} rho={pearson(spy, row['ret10']):+.3f}")

print("\n=== SELECTED PAIRS ===")
pairs = [("FBK", "ACMR"), ("FBK", "CRWV"), ("ACMR", "CRWV"), ("AVGO", "UAL"),
         ("AVGO", "CRWV"), ("UAL", "GPI"), ("GOOG", "NVDA"), ("NVDU", "NVDA")]
for left, right in pairs:
    print(f"{left}~{right:5} rho={pearson(bars[left]['ret10'], bars[right]['ret10']):+.3f}")

print("\n=== LAST 12 BARS (key names) ===")
for ticker in ["FBK", "ACMR", "CRWV", "OPEN", "BCC", "NVDA", "WTM", "NVDU",
               "AVGO", "UAL", "GPI", "GOOG", "RDDT", "ZS", "ITRN", "AMZN", "GDDY", "GEV"]:
    print(f"\n-- {ticker} --")
    for bar in bars[ticker]["bars_last12"]:
        print(f"  {bar['date']} O={bar['open']:8.2f} H={bar['high']:8.2f} "
              f"L={bar['low']:8.2f} C={bar['close']:8.2f} V={bar['volume']:>12,}")
