"""Quick quote sanity check for the 15-ticker entry monitor watchlist (cron-safe, no heredoc)."""
import sys

import yfinance as yf

TICKERS = [
    "GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK",
    "AMZN", "MRVL", "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV",
]


def fetch_last_two_closes(tickers: list[str]):
    """Return the daily close frame, or raise if the batch download fails."""
    data = yf.download(
        tickers, period="2d", interval="1d",
        progress=False, threads=True, auto_adjust=False,
    )
    return data["Close"]


def print_quote(ticker: str, closes) -> None:
    try:
        series = closes[ticker].dropna()
        last, prev = float(series.iloc[-1]), float(series.iloc[-2])
        print(f"{ticker:5s} last={last:.2f} prev={prev:.2f} chg={(last / prev - 1) * 100:+.2f}%")
    except Exception as exc:
        print(f"{ticker:5s} ERR {exc}")


def main() -> int:
    try:
        closes = fetch_last_two_closes(TICKERS)
    except Exception as exc:  # network / throttling failures are non-fatal
        print(f"DL FAIL {exc}")
        return 1

    for ticker in TICKERS:
        print_quote(ticker, closes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
