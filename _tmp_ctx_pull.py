"""Pull trade journal + recent price structure for the entry-monitor expert review."""
import json
import os
import sys

import pandas as pd
import yfinance as yf

SCRIPTS = "/root/.hermes/profiles/trader/scripts"


def journal_snapshot():
    path = os.path.join(SCRIPTS, "trade_journal.json")
    if not os.path.exists(path):
        return {"error": "missing trade_journal.json"}
    with open(path) as handle:
        return json.load(handle)


def price_snapshot(tickers):
    out = {}
    for ticker in tickers:
        try:
            df = yf.Ticker(ticker).history(period="6mo", interval="1d", auto_adjust=False)
            df = df[df["Volume"] > 0]
            if len(df) == 0:
                out[ticker] = {"error": "no data"}
                continue
            close, high, low, volume = df["Close"], df["High"], df["Low"], df["Volume"]
            true_range = pd.concat(
                [high - low, (high - close.shift()).abs(), (low - close.shift()).abs()], axis=1
            ).max(axis=1)
            out[ticker] = {
                "last_date": str(df.index[-1].date()),
                "close": round(float(close.iloc[-1]), 2),
                "chg1d": round(float(close.iloc[-1] / close.iloc[-2] - 1) * 100, 2),
                "hi20": round(float(high.tail(20).max()), 2),
                "lo20": round(float(low.tail(20).min()), 2),
                "hi60": round(float(high.tail(60).max()), 2),
                "lo60": round(float(low.tail(60).min()), 2),
                "sma20": round(float(close.rolling(20).mean().iloc[-1]), 2),
                "sma50": round(float(close.rolling(50).mean().iloc[-1]), 2) if len(close) >= 50 else None,
                "sma200": round(float(close.rolling(200).mean().iloc[-1]), 2) if len(close) >= 200 else None,
                "atr14": round(float(true_range.rolling(14).mean().iloc[-1]), 2),
                "vol_ratio": round(float(volume.iloc[-1] / volume.tail(20).mean()), 2),
                "last5": [
                    [
                        str(index.date()),
                        round(float(row.Close), 2),
                        round(float(row.Low), 2),
                        round(float(row.High), 2),
                        round(float(row.Volume) / 1e6, 1),
                    ]
                    for index, row in df.tail(5).iterrows()
                ],
            }
        except Exception as exc:  # noqa: BLE001 - surface any feed failure per ticker
            out[ticker] = {"error": str(exc)}
    return out


def main():
    tickers = sys.argv[1:] or ["AMZN", "ZS", "FBK", "GEV"]
    print(json.dumps({"journal": journal_snapshot(), "prices": price_snapshot(tickers)}, indent=1, default=str))


if __name__ == "__main__":
    main()
