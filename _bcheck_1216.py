#!/usr/bin/env python3
"""Sanity checks: sleeve accounting, sp -4.67% vs -1.27%, and identify the 2% proximity names."""
import json

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
with open(f"{SCRIPTS}/_bars_1216.json") as handle:
    bars = json.load(handle)

print("=== SPY GATE HISTORY ===")
spy = bars["SPY"]
for bar in spy["bars_last12"]:
    print(f"  {bar['date']} C={bar['close']:.2f}")

print("\n=== 6m low check: is 15 Dec a fresh 6m low? ===")
for ticker in ["NVDA", "NVDU", "BCC", "FBK", "ACMR", "AMKR", "OPEN", "WTM", "GEV", "MKSI", "GOOG"]:
    row = bars[ticker]
    last = row["last"]
    is_new = last["low"] <= row["low6m"]
    print(f"{ticker:5} low={last['low']:9.2f} lo6m={row['low6m']:9.2f} fresh6m_low={is_new}")

print("\n=== SLEEVE ACCOUNTING ===")
with open(f"{SCRIPTS}/v5_paper_state_x.json") as handle:
    sleeve = json.load(handle)
print("capital", sleeve["capital"], "peak", sleeve["peak_capital"])
for p in sleeve["positions"]:
    print(p["ticker"], p["entry_price"], p["shares"], "pnl_per_share",
          round(bars[p["ticker"]]["last"]["close"] - p["entry_price"], 2))
