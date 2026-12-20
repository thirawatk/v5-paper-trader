"""Print the last few daily OHLCV bars so close prices can be reconciled."""
import datetime
import json
import urllib.request

USER_AGENT = {"User-Agent": "Mozilla/5.0"}
BARS_TO_SHOW = 4


def print_recent_bars(ticker):
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        "?range=10d&interval=1d"
    )
    request = urllib.request.Request(url, headers=USER_AGENT)
    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.load(response)["chart"]["result"][0]

    quote = result["indicators"]["quote"][0]
    timestamps = result["timestamp"]
    meta = result["meta"]
    print(f"== {ticker} ==")
    for index in range(-BARS_TO_SHOW, 0):
        day = datetime.datetime.fromtimestamp(
            timestamps[index], datetime.timezone.utc
        ).strftime("%m-%d")
        print(
            f"  {day} O{quote['open'][index]:.2f} H{quote['high'][index]:.2f} "
            f"L{quote['low'][index]:.2f} C{quote['close'][index]:.2f} "
            f"V{quote['volume'][index]:,}"
        )
    print(
        f"  marketPrice={meta.get('regularMarketPrice')} "
        f"prevClose={meta.get('previousClose')} "
        f"chartPrevClose={meta.get('chartPreviousClose')}"
    )


def main():
    for ticker in ["AMZN", "AMKR", "ACMR", "SPY", "NVDA", "ZS"]:
        print_recent_bars(ticker)


if __name__ == "__main__":
    main()
