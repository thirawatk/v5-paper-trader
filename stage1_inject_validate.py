"""Validate the stage-1 inject file against the V5 sleeve's real rules.

Per order: required keys, buy-stop = bar high + 0.05, stop below bar low,
TP1 >= 1.2R, TP2 > TP1, risk_pct == 0.005, sizing inside the $1,000 sleeve
(risk budget and the 25% notional cap), and that the 23 Nov bar could not
already have filled the order.
"""

import json
import os

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
INJECT_FILE = os.path.join(SCRIPTS_DIR, "v5_inject_current.json")
SLEEVE_EQUITY = 1000.0
EXPECTED_RISK_PCT = 0.005
MAX_POSITION_WEIGHT = 0.25
MAX_ORDERS = 3

BUY_STOP_BUFFER = 0.05      # stop-order entry sits just above the trigger candle high
STOP_BUFFER = 0.10          # stop sits just below the trigger candle low
MIN_TP1_R = 1.2

# ticker -> (bar_high, bar_low, atr14) from stage1_signals_2026-11-24.csv
BAR_2026_11_23 = {
    "HPQ": {"high": 29.12, "low": 28.33, "atr": 1.17},
    "LKQ": {"high": 19.29, "low": 18.37, "atr": 0.79},
}


class InvalidOrder(ValueError):
    """An injected order violates a sleeve rule or disagrees with the source bar."""


def load_inject_file():
    with open(INJECT_FILE) as handle:
        return json.load(handle)


def order_id(order):
    return "%s-%s" % (order["ticker"], order["as_of"])


def check_geometry(order, bar):
    entry, stop = order["buy_stop"], order["stop"]
    risk_per_share = entry - stop

    if order["risk_pct"] != EXPECTED_RISK_PCT:
        raise InvalidOrder("%s: risk_pct %s != %s" % (order["ticker"], order["risk_pct"], EXPECTED_RISK_PCT))
    if abs(entry - (bar["high"] + BUY_STOP_BUFFER)) > 1e-6:
        raise InvalidOrder("%s: buy_stop %.2f != bar high %.2f + %.2f" % (order["ticker"], entry, bar["high"], BUY_STOP_BUFFER))
    if stop >= bar["low"] - STOP_BUFFER + 1e-6:
        raise InvalidOrder("%s: stop %.2f not below bar low %.2f - %.2f" % (order["ticker"], stop, bar["low"], STOP_BUFFER))
    if risk_per_share <= 0:
        raise InvalidOrder("%s: stop >= buy_stop" % order["ticker"])
    if order["tp1"] < entry + MIN_TP1_R * risk_per_share - 1e-6:
        raise InvalidOrder("%s: TP1 %.2f is under %.1fR" % (order["ticker"], order["tp1"], MIN_TP1_R))
    if order["tp2"] <= order["tp1"]:
        raise InvalidOrder("%s: TP2 %.2f <= TP1 %.2f" % (order["ticker"], order["tp2"], order["tp1"]))
    if bar["high"] >= entry:
        raise InvalidOrder("%s: 23 Nov high already above buy_stop (would fill on arm)" % order["ticker"])


def size_position(order):
    """Mirror fill_injected_orders(): fractional shares, risk budget, 25% weight cap."""
    entry = order["buy_stop"]
    risk_per_share = entry - order["stop"]
    risk_budget = SLEEVE_EQUITY * order["risk_pct"]
    shares = round(min(risk_budget / risk_per_share,
                       SLEEVE_EQUITY * MAX_POSITION_WEIGHT / entry,
                       SLEEVE_EQUITY / entry), 4)
    return shares, shares * entry, shares * risk_per_share


def describe(order, shares, notional, risk):
    entry, risk_per_share = order["buy_stop"], order["buy_stop"] - order["stop"]
    return ("%-4s entry %7.2f stop %7.2f risk/sh %5.2f (%4.2f ATR) shares %6.4f "
            "notional %7.2f risk $%5.2f | TP1 %6.2f (%4.2fR) TP2 %6.2f (%4.2fR)"
            % (order["ticker"], entry, order["stop"], risk_per_share,
               risk_per_share / BAR_2026_11_23[order["ticker"]]["atr"],
               shares, notional, risk,
               order["tp1"], (order["tp1"] - entry) / risk_per_share,
               order["tp2"], (order["tp2"] - entry) / risk_per_share))


def main():
    board = load_inject_file()
    orders = board["orders"]

    if board["as_of"] != "2026-11-24":
        raise InvalidOrder("as_of %s is not today's session date" % board["as_of"])
    if not 0 < len(orders) <= MAX_ORDERS:
        raise InvalidOrder("%d orders, max %d" % (len(orders), MAX_ORDERS))

    total_risk = total_notional = 0.0
    seen_ids = set()
    for order in orders:
        ticker = order["ticker"]
        if ticker not in BAR_2026_11_23:
            raise InvalidOrder("%s has no source bar" % ticker)
        order["as_of"] = board["as_of"]
        if order_id(order) in seen_ids:
            raise InvalidOrder("%s: duplicate order id" % ticker)
        seen_ids.add(order_id(order))

        check_geometry(order, BAR_2026_11_23[ticker])
        shares, notional, risk = size_position(order)
        print(describe(order, shares, notional, risk))
        total_risk += risk
        total_notional += notional

    print("\norders %d | ids %s" % (len(orders), ", ".join(sorted(seen_ids))))
    print("total risk $%.2f (%.2f%% of sleeve) | notional $%.2f (%.1f%%)"
          % (total_risk, total_risk / SLEEVE_EQUITY * 100,
             total_notional, total_notional / SLEEVE_EQUITY * 100))
    print("OK")


if __name__ == "__main__":
    main()
