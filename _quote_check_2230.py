"""Verify the 22:30 monitor snapshot against a fresh Yahoo daily fetch.

Used to confirm the NVDU print and the book prices before writing the alert file.
"""
import yfinance as yf

TICKERS = ("NVDA", "NVDU", "SPY", "ZS", "AMZN", "CRWV", "GEV", "FBK", "AMKR")


def describe_last_two_bars(ticker: str) -> str:
    history = yf.Ticker(ticker).history(period="5d", interval="1d", auto_adjust=False)
    if history.empty:
        return f"{ticker}: EMPTY"
    last_bar = history.iloc[-1]
    prior_bar = history.iloc[-2] if len(history) > 1 else last_bar
    change_pct = (last_bar["Close"] / prior_bar["Close"] - 1) * 100
    return (
        f"{ticker}: close={last_bar['Close']:.2f} prev={prior_bar['Close']:.2f} "
        f"chg={change_pct:+.2f}% vol={last_bar['Volume']:,.0f} bar={history.index[-1].date()}"
    )


def main() -> None:
    for ticker in TICKERS:
        try:
            print(describe_last_two_bars(ticker))
        except Exception as exc:  # noqa: BLE001 - probe: report and continue to next ticker
            print(f"{ticker}: ERR {exc}")


if __name__ == "__main__":
    main()
