#!/usr/bin/env python3
"""Probe SPY and VIX quotes for the 20:30 ICT intraday monitor header."""
import json
import urllib.request


def fetch_chart(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=5d&interval=1d"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read())


def describe(symbol):
    try:
        chart = fetch_chart(symbol)["chart"]["result"][0]
        meta = chart["meta"]
        closes = [c for c in chart["indicators"]["quote"][0]["close"] if c is not None]
        print(symbol, "price=", meta.get("regularMarketPrice"),
              "pre=", meta.get("preMarketPrice"),
              "prevClose=", meta.get("chartPreviousClose"),
              "lastCloses=", [round(c, 2) for c in closes[-3:]],
              "marketTime=", meta.get("regularMarketTime"))
    except Exception as error:
        print(symbol, "ERROR", repr(error))


for ticker in ("SPY", "^VIX"):
    describe(ticker)
