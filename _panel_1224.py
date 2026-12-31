#!/usr/bin/env python3
"""Panel geometry for the 24 Dec 2026 04:30 review: regime, R multiples, correlations, sizing."""
import json
import sys

import yfinance as yf

SCRIPTS = "/root/.hermes/profiles/trader/scripts"
RISK_UNIT = 73.27      # 1% of $7,326.71 cash
NOTIONAL_CAP = 293.07  # 4% single-name cap
LOOKBACK_BARS = 20


def _load_math():
    return {row["ticker"]: row for row in json.load(open(f"{SCRIPTS}/_math_1224.json"))}


def _benchmark_frame():
    return yf.Ticker("SPY").history(period="6mo", interval="1d")


def _wilder(series, period=14):
    """Wilder smoothing over a list of positive numbers."""
    avg = sum(series[:period]) / period
    for value in series[period:]:
        avg = (avg * (period - 1) + value) / period
    return avg


def benchmark_stats():
    frame = _benchmark_frame()
    closes = [float(v) for v in frame["Close"]]
    highs = [float(v) for v in frame["High"]]
    lows = [float(v) for v in frame["Low"]]
    volumes = [float(v) for v in frame["Volume"]]

    gains = [max(closes[i] - closes[i - 1], 0.0) for i in range(1, len(closes))]
    losses = [max(closes[i - 1] - closes[i], 0.0) for i in range(1, len(closes))]
    rsi = 100.0 - 100.0 / (1.0 + _wilder(gains) / _wilder(losses))

    true_ranges = [
        max(highs[i] - lows[i], abs(highs[i] - closes[i - 1]), abs(lows[i] - closes[i - 1]))
        for i in range(1, len(closes))
    ]
    atr = _wilder(true_ranges)

    span = highs[-1] - lows[-1]
    return {
        "date": str(frame.index[-1].date()),
        "close": round(closes[-1], 2),
        "chg_pct": round((closes[-1] / closes[-2] - 1) * 100, 2),
        "rsi_w": round(rsi, 2),
        "atr": round(atr, 2),
        "atr_pct": round(atr / closes[-1] * 100, 2),
        "close_loc": round((closes[-1] - lows[-1]) / span * 100, 1) if span > 0 else None,
        "volx": round(volumes[-1] / (sum(volumes[-21:-1]) / 20), 2),
        "sma20": round(sum(closes[-20:]) / 20, 2),
        "sma50": round(sum(closes[-50:]) / 50, 2),
        "ema200": round(_ema(closes, 200), 2),
        "hi20": round(max(highs[-LOOKBACK_BARS:]), 2),
        "vol_series": [
            {"date": str(frame.index[i].date()), "volume_m": round(volumes[i] / 1e6, 2),
             "volx": round(volumes[i] / (sum(volumes[max(0, i - 20):i]) / max(1, len(volumes[max(0, i - 20):i]))), 2)}
            for i in range(len(closes) - 5, len(closes))
        ],
    }


def _ema(closes, period=200):
    k = 2.0 / (period + 1)
    ema = sum(closes[:period]) / period
    for price in closes[period:]:
        ema = price * k + ema * (1 - k)
    return ema


def correlations(tickers):
    """10-session close-to-close return correlation of each name vs SPY."""
    frame = yf.Ticker("SPY").history(period="1mo", interval="1d")
    spy_returns = [float(frame["Close"].iloc[i]) / float(frame["Close"].iloc[i - 1]) - 1
                   for i in range(len(frame) - 10, len(frame))]
    out = {}
    for ticker in tickers:
        hist = yf.Ticker(ticker).history(period="1mo", interval="1d")
        closes = [float(v) for v in hist["Close"]]
        rets = [closes[i] / closes[i - 1] - 1 for i in range(len(closes) - 10, len(closes))]
        n = min(len(rets), len(spy_returns))
        if n < 5:
            continue
        x, y = rets[-n:], spy_returns[-n:]
        mx, my = sum(x) / n, sum(y) / n
        cov = sum((a - mx) * (b - my) for a, b in zip(x, y))
        vx = sum((a - mx) ** 2 for a in x) ** 0.5
        vy = sum((b - my) ** 2 for b in y) ** 0.5
        out[ticker] = round(cov / (vx * vy), 3) if vx and vy else None
    return out


def geometry(entry, stop, tp1, tp2=None):
    """R multiples and breakeven win probability, plus stop width in ATR when given."""
    risk = entry - stop
    if risk <= 0:
        return {"valid": False, "reason": "stop at/above entry"}
    r1 = (tp1 - entry) / risk
    r2 = (tp2 - entry) / risk if tp2 else None
    return {"valid": True, "risk": round(risk, 2), "r1": round(r1, 2),
            "p_be_r1": round(1 / (1 + r1) * 100, 1),
            "r2": round(r2, 2) if r2 else None,
            "p_be_r2": round(1 / (1 + r2) * 100, 1) if r2 else None}


def sizing(entry, stop):
    risk = entry - stop
    shares_by_risk = int(RISK_UNIT // risk) if risk > 0 else 0
    shares_by_cap = int(NOTIONAL_CAP // entry) if entry > 0 else 0
    shares = min(shares_by_risk, shares_by_cap)
    return {"shares": shares, "notional": round(shares * entry, 2),
            "risk_dollars": round(shares * risk, 2),
            "cap_binds": shares_by_cap < shares_by_risk,
            "cap_shares": shares_by_cap}


def main():
    math_rows = _load_math()
    book = benchmark_stats()
    corr_tickers = ["GOOG", "RDDT", "GDDY", "AMZN", "GEV", "ACMR", "CRWV", "MRVL",
                    "NVDA", "FBK", "BCC", "MKSI", "AMKR", "ZS", "OPEN"]
    cors = correlations(corr_tickers)

    print("=== REGIME (SPY) ===")
    print(json.dumps({k: v for k, v in book.items() if k != "vol_series"}, indent=1))
    print("last 5 sessions volume:")
    for row in book["vol_series"]:
        print("  ", row)

    print("\n=== CORRELATIONS (10d vs SPY) ===")
    for ticker, value in sorted(cors.items(), key=lambda kv: (kv[1] is None, kv[1])):
        print(f"  {ticker:<6}{value}")

    print("\n=== CANDIDATE GATES (calc -> gate rating) ===")
    gates = {
        "GOOG": {"entry": 292.66, "stop": 282.56, "tp1": 295.77},
        "RDDT": {"entry": 116.43, "stop": 110.32, "tp1": 130.00},
        "GDDY": {"entry": 106.85, "stop": 101.00, "tp1": 114.00, "tp2": 118.00},
        "AMZN": {"entry": 273.50, "stop": 267.03, "tp1": 285.00, "tp2": 290.00},
        "CRWV": {"entry": 55.84, "stop": 50.40, "tp1": 58.72, "tp2": 65.30},
        "ACMR": {"entry": 41.03, "stop": 35.72, "tp1": 41.58},
        "AMKR": {"entry": 33.56, "stop": 28.94, "tp1": 36.85, "tp2": 40.00},
        "MRVL": {"entry": 176.92, "stop": 157.47, "tp1": 207.03},
        "NVDA": {"entry": 141.72, "stop": 133.89, "tp1": 160.00},
        "FBK": {"entry": 43.21, "stop": 42.54, "tp1": 46.50, "tp2": 48.20},
        "MKSI": {"entry": 213.27, "stop": 191.89, "tp1": 216.40},
        "BCC": {"entry": 56.10, "stop": 54.47, "tp1": 60.00},
    }
    for ticker, g in gates.items():
        row = math_rows[ticker]
        geom = geometry(g["entry"], g["stop"], g["tp1"], g.get("tp2"))
        atr_stop = round((g["entry"] - g["stop"]) / row["atr"], 2)
        size = sizing(g["entry"], g["stop"])
        to_gate = round((g["entry"] / row["px"] - 1) * 100, 2)
        print(f"{ticker:<6} px {row['px']:>8.2f} gate {g['entry']:>8.2f} ({to_gate:+.2f}% away) "
              f"stopATR {atr_stop} R1 {geom.get('r1')} p_be {geom.get('p_be_r1')}% "
              f"R2 {geom.get('r2')} shares {size['shares']} notion {size['notional']} "
              f"risk$ {size['risk_dollars']} capBinds {size['cap_binds']}")

    print("\n=== ALL NAMES: distance to hi20 / lo20, vol, closeLoc ===")
    for ticker, row in math_rows.items():
        d_hi = (row["px"] / row["hi20"] - 1) * 100
        d_lo = (row["px"] / row["lo20"] - 1) * 100
        print(f"{ticker:<6} px {row['px']:>9.2f} RSIw {row['rsi_w']:>5.1f} ATR% {row['atr_pct']:>5.2f} "
              f"cLoc {row['close_loc']:>5.1f} vol {row['volx']:>4.2f} vsHi20 {d_hi:>6.2f}% vsLo20 {d_lo:>6.2f}%")


if __name__ == "__main__":
    main()
