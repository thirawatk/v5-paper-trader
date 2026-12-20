#!/usr/bin/env python3
"""Small-cap R:R watchlist — the kanban consensus finalists plus the gem screen.

Prints a full table with --table; otherwise stays silent unless a name is
inside 1.5% of its entry level (alert-only, no "all OK" messages).
"""
import json
import os
import sys
import urllib.request
from datetime import date

SLEEVE = 29_000.0
RISK_PCT = 0.01
ZONE_PCT = 0.015
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "rr_watchlist_state.json")

LEVELS = {
    "WTM": {"entry": 2250.00, "stop": 2150.00, "tp1": 2606.00, "fair": 4416.00,
            "mcap_m": 5349, "type": "limit", "note": "49% MoS, uptrend, 3 sh"},
    "FAF": {"entry": 69.50, "stop": 63.00, "tp1": 97.30, "fair": 97.30,
            "mcap_m": 6842, "type": "trigger", "note": "confirm close > 69.50"},
    "NPB": {"entry": 16.72, "stop": 13.80, "tp1": 28.10, "fair": 28.10,
            "mcap_m": 545, "type": "trigger", "note": "weakest tape; needs 16.72"},
    "RM": {"entry": 40.83, "stop": 35.32, "tp1": 58.50, "fair": 58.50,
           "mcap_m": 324, "type": "trigger", "note": "reclaim 40.83; D/E 4.7"},
    "VEL": {"entry": 17.63, "stop": 15.00, "tp1": 34.10, "fair": 34.10,
            "mcap_m": 696, "type": "limit", "note": "trade-only; credit risk"},
    "UHS": {"entry": 172.00, "stop": 160.00, "tp1": 215.00, "fair": 215.00,
            "mcap_m": 11520, "type": "limit", "note": "needs another 12% off"},
    "EG": {"entry": 431.19, "stop": 407.18, "tp1": 628.00, "fair": 628.00,
           "mcap_m": 15229, "type": "trigger", "note": "reserve print first; data unreliable"},
    "ITRN": {"entry": 50.15, "stop": 48.10, "tp1": 53.60, "fair": 55.10,
             "mcap_m": 984, "type": "limit", "not_before": "2026-11-24",
             "fixed_shares": 60,
             "note": "post-print only; 60 sh; TP2 55.10"},
}


def fetch_price(ticker):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           "?range=5d&interval=1d")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.load(resp)
        result = data["chart"]["result"][0]
        price = result["meta"].get("regularMarketPrice")
        if price:
            return float(price)
        closes = [c for c in result["indicators"]["quote"][0]["close"] if c]
        return float(closes[-1]) if closes else None
    except Exception:
        return None


def build_row(ticker, levels, price):
    entry = levels["entry"]
    stop = levels["stop"]
    target = levels["tp1"]
    risk_per_share = entry - stop
    reward_per_share = target - entry
    rr = reward_per_share / risk_per_share if risk_per_share > 0 else 0.0
    shares = levels.get("fixed_shares") or (
        int((SLEEVE * RISK_PCT) // risk_per_share) if risk_per_share > 0 else 0
    )
    distance_pct = (price / entry - 1) * 100
    entry_type = levels.get("type", "limit")
    if entry_type == "limit":
        in_zone = price <= entry * 1.005
    else:
        in_zone = price >= entry * 0.995
    return {
        "ticker": ticker,
        "price": price,
        "mcap_m": levels.get("mcap_m", 0),
        "entry": entry,
        "stop": stop,
        "target": target,
        "rr": rr,
        "shares": shares,
        "position": shares * entry,
        "distance_pct": distance_pct,
        "in_zone": in_zone,
        "entry_type": entry_type,
        "note": levels["note"],
    }


def format_table(rows):
    header = (f"**R:R Watchlist — {len(rows)} names**\n\n"
              "| Name | Mkt cap | Price | Entry | Stop | TP1 | R:R | Sh | Pos % | Dist | Note |\n"
              "|---|---|---|---|---|---|---|---|---|---|---|")
    lines = [header]
    today = date.today().isoformat()
    for r in rows:
        if r.get("not_before") and today < r["not_before"]:
            dist = f"from {r['not_before']}"
        elif r["in_zone"]:
            dist = "IN ZONE"
        else:
            dist = f"{r['distance_pct']:+.1f}%"
        pos_pct = r["position"] / SLEEVE * 100
        lines.append(
            f"| {r['ticker']} | ${r['mcap_m']/1000:,.1f}B | ${r['price']:,.2f} | ${r['entry']:,.2f} | "
            f"${r['stop']:,.2f} | ${r['target']:,.2f} | {r['rr']:.1f}:1 | "
            f"{r['shares']} | {pos_pct:.1f}% | {dist} | {r['note']} |"
        )
    return "\n".join(lines)


def format_alerts(rows):
    alerts = [r for r in rows if r["in_zone"]]
    if not alerts:
        return ""
    lines = ["**R:R Watchlist — entry zone hit**"]
    for r in alerts:
        lines.append(
            f"- **{r['ticker']}** ${r['price']:,.2f} vs entry ${r['entry']:,.2f} "
            f"({r['distance_pct']:+.1f}%) · stop ${r['stop']:,.2f} · "
            f"TP1 ${r['target']:,.2f} · {r['rr']:.1f}:1 · {r['shares']} sh "
            f"(${r['position']:,.0f}) · {r['note']}"
        )
    return "\n".join(lines)


def load_state():
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(state):
    try:
        with open(STATE_FILE, "w") as f:
            json.dump(state, f, indent=2, sort_keys=True)
    except Exception:
        pass


def main():
    rows = []
    for ticker, levels in LEVELS.items():
        price = fetch_price(ticker)
        if price is None:
            continue
        row = build_row(ticker, levels, price)
        row["not_before"] = levels.get("not_before")
        rows.append(row)

    if "--table" in sys.argv:
        print(format_table(rows))
        return

    state = load_state()
    new_alerts = []
    today = date.today().isoformat()
    for row in rows:
        if row.get("not_before") and today < row["not_before"]:
            continue
        was_in_zone = bool(state.get(row["ticker"], False))
        if row["in_zone"] and not was_in_zone:
            new_alerts.append(row)
        state[row["ticker"]] = row["in_zone"]
    save_state(state)

    output = format_alerts(new_alerts)
    if output:
        print(output)


if __name__ == "__main__":
    main()
