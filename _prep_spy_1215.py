#!/usr/bin/env python3
"""SPY regime gate + last-5-bar dump for the 15 Dec 2026 panel."""
import json

import yfinance as yf

PREP = "/root/.hermes/profiles/trader/cache/scratch/prep_1215.json"
GATE_LEVEL = 732.71


def wilder(values, period=14):
    """Wilder-smoothed series given a seeding list of length >= period."""
    out = sum(values[:period]) / period
    for i in range(period, len(values)):
        out = (out * (period - 1) + values[i]) / period
    return out


def spy_summary():
    hist = yf.Ticker("SPY").history(period="1y").dropna()
    closes = [float(x) for x in hist["Close"].tolist()]
    highs = [float(x) for x in hist["High"].tolist()]
    lows = [float(x) for x in hist["Low"].tolist()]
    vols = [float(x) for x in hist["Volume"].tolist()]
    gains = [max(closes[i] - closes[i - 1], 0.0) for i in range(1, len(closes))]
    losses = [max(closes[i - 1] - closes[i], 0.0) for i in range(1, len(closes))]
    avg_loss = wilder(losses)
    rsi = 100.0 - 100.0 / (1.0 + wilder(gains) / avg_loss) if avg_loss else 100.0
    trs = [max(highs[i] - lows[i], abs(highs[i] - closes[i - 1]),
               abs(lows[i] - closes[i - 1])) for i in range(1, len(closes))]
    atr = wilder(trs)
    return {
        "date": str(hist.index[-1].date()),
        "close": round(closes[-1], 2),
        "chg_pct": round((closes[-1] / closes[-2] - 1) * 100, 2),
        "rsi_w": round(rsi, 2), "atr14": round(atr, 2),
        "sma20": round(sum(closes[-20:]) / 20, 2),
        "sma50": round(sum(closes[-50:]) / 50, 2),
        "sma200": round(sum(closes[-200:]) / 200, 2),
        "vol_x": round(vols[-1] / (sum(vols[-21:-1]) / 20), 2),
        "pct_vs_gate": round((closes[-1] / GATE_LEVEL - 1) * 100, 2),
        "gate_open": closes[-1] > GATE_LEVEL,
        "last5": [{"date": str(hist.index[i].date()), "close": round(closes[i], 2),
                   "vol_x": round(vols[i] / (sum(vols[-21:-1]) / 20), 2)}
                  for i in range(-5, 0)],
    }


def main():
    spy = spy_summary()
    rows = json.load(open(PREP))
    rows["SPY"] = spy
    with open(PREP, "w") as fh:
        json.dump(rows, fh, indent=1)

    print(f"SPY {spy['date']} close ${spy['close']} ({spy['chg_pct']:+.2f}%) "
          f"RSI(W) {spy['rsi_w']} ATR ${spy['atr14']} vol {spy['vol_x']}x")
    print(f"SPY SMA20 ${spy['sma20']} SMA50 ${spy['sma50']} SMA200 ${spy['sma200']}")
    print(f"GATE ${GATE_LEVEL}: {spy['pct_vs_gate']:+.2f}% -> "
          f"{'OPEN' if spy['gate_open'] else 'CLOSED'}")

    print("\n=== last5 bars (date, H, L, C, volx) ===")
    for ticker, row in rows.items():
        if ticker == "SPY" or "error" in row:
            continue
        bars = [(b["date"][5:], b["high"], b["low"], b["close"], b["vol_x"])
                for b in row["last5"]]
        print(f"{ticker:6} {bars}")


if __name__ == "__main__":
    main()
