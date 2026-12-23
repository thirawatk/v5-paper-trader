#!/usr/bin/env python3
"""Verify the 23 Dec 2026 panel arithmetic: Wilder-seeded RSI/ATR, close location,
volume ratio, 20d extremes, and the measured 10-session correlation matrix."""
import json
import statistics

BARS_PATH = "/root/.hermes/profiles/trader/scripts/_bars_1223.json"
CORE = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
        "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
SLEEVE = ["ON", "DXPE", "MTZ", "GFS", "MCHP", "ADI", "TXN", "VLO", "AVGO"]
TABLE_FIELDS = ("ticker", "px", "chg_pct", "rsi_w", "atr", "atr_pct", "close_loc",
                "volx", "sma20", "sma50", "sma100", "hi20", "lo20", "hi6m", "lo6m",
                "last_date")


def correlation(first_series, second_series):
    overlap = min(len(first_series), len(second_series))
    first, second = first_series[-overlap:], second_series[-overlap:]
    first_mean, second_mean = statistics.fmean(first), statistics.fmean(second)
    numerator = sum((x - first_mean) * (y - second_mean) for x, y in zip(first, second))
    denominator = (
        sum((x - first_mean) ** 2 for x in first)
        * sum((y - second_mean) ** 2 for y in second)
    ) ** 0.5
    return round(numerator / denominator, 3) if denominator else None


def build_rows(charts):
    rows = []
    for ticker in CORE + SLEEVE:
        chart = charts.get(ticker)
        if not chart or "error" in chart:
            rows.append({"ticker": ticker, "error": (chart or {}).get("error", "missing")})
            continue
        rows.append({
            "ticker": ticker,
            "px": chart["last"]["close"],
            "chg_pct": chart["chg_pct"],
            "rsi_w": chart["rsi_wilder"],
            "atr": chart["atr14"],
            "atr_pct": chart["atr_pct"],
            "close_loc": chart["close_loc_pct"],
            "volx": chart["vol_ratio"],
            "sma20": chart["sma20"],
            "sma50": chart["sma50"],
            "sma100": chart["sma100"],
            "hi20": chart["high20"],
            "lo20": chart["low20"],
            "hi6m": chart["high6m"],
            "lo6m": chart["low6m"],
            "last_date": chart["last_date"],
            "bar": chart["last"],
        })
    return rows


def print_table(rows):
    header = (f"{'TKR':6}{'PX':>9}{'CHG%':>7}{'RSI':>7}{'ATR':>8}{'ATR%':>6}{'cLoc%':>7}"
              f"{'VOLx':>6}{'SMA20':>9}{'SMA50':>9}{'hi20':>9}{'lo20':>9}")
    print(header)
    for row in rows:
        if "error" in row:
            print(row["ticker"], "ERROR", row["error"])
            continue
        print(f"{row['ticker']:6}{row['px']:>9.2f}{row['chg_pct']:>7.2f}{row['rsi_w']:>7.1f}"
              f"{row['atr']:>8.2f}{row['atr_pct']:>6.2f}{row['close_loc']:>7.1f}"
              f"{row['volx']:>6.2f}{row['sma20']:>9.2f}{row['sma50']:>9.2f}"
              f"{row['hi20']:>9.2f}{row['lo20']:>9.2f}")


def print_correlations(charts):
    spy_returns = charts["SPY"]["ret10"]
    pairs = []
    for ticker in CORE + SLEEVE:
        chart = charts.get(ticker)
        if chart and "error" not in chart:
            pairs.append((correlation(spy_returns, chart["ret10"]), ticker))
    print("\n--- SPY 10-session returns correlation ---")
    for value, ticker in sorted(pairs, reverse=True):
        print(f"SPY~{ticker:6} {value}")


def print_benchmark(charts):
    spy = charts["SPY"]
    fields = ("last", "chg_pct", "rsi_wilder", "atr14", "atr_pct", "close_loc_pct",
              "vol_ratio", "sma20", "sma50", "ema200", "high20")
    print("\n--- SPY state ---")
    print(json.dumps({field: spy[field] for field in fields}, indent=1))


def main():
    charts = json.load(open(BARS_PATH))
    rows = build_rows(charts)
    print_table(rows)
    print_correlations(charts)
    print_benchmark(charts)
    json.dump(rows, open("/root/.hermes/profiles/trader/scripts/_math_1223.json", "w"), indent=1)
    print("\nwritten _math_1223.json")


if __name__ == "__main__":
    main()
