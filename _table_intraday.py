"""Intraday quote/indicator table for the 15 monitor tickers.

The monitor only prints names that fired. The intraday alert needs a full
15-row table, so this dumps one compact JSON row per ticker using the same
data source (TradingView primary, Yahoo fallback) as monitor_entries.py.
"""
import json
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")
import monitor_entries as me  # noqa: E402

MONITOR_TICKERS = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN",
                   "MRVL", "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV"]


def build_row(ticker):
    """Return one table row for `ticker`, or an error row when data is missing."""
    assessment = me.analyze_ticker(ticker)
    if not assessment:
        return {"ticker": ticker, "error": "no data"}
    try:
        verdict = me.get_verdict(assessment)
    except Exception as exc:  # verdict is advisory; never drop the row for it
        verdict = f"n/a ({exc})"
    return {
        "ticker": ticker,
        "price": round(assessment["price"], 2),
        "chg_pct": assessment["chg_pct"],
        "rsi": assessment["rsi14"],
        "stoch": assessment["stoch_k"],
        "vol": assessment["vol_ratio"],
        "regime": assessment["regime"],
        "sma20": assessment["sma20"],
        "sma50": assessment["sma50"],
        "sma100": assessment["sma100"],
        "atr": assessment["atr14"],
        "macd_hist": assessment["macd_hist"],
        "verdict": verdict,
    }


print(json.dumps([build_row(ticker) for ticker in MONITOR_TICKERS], indent=1))
