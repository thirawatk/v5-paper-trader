"""Print the last five daily closes for one ticker — used to reconcile feed discrepancies."""
import sys

from _fast_bars_1118 import fetch_daily_bars


def main():
    ticker = sys.argv[1] if len(sys.argv) > 1 else "GDDY"
    frame = fetch_daily_bars(ticker)
    for date, row in frame.tail(5).iterrows():
        print(f"{ticker} {date} O {row['open']:.2f} H {row['high']:.2f} L {row['low']:.2f} "
              f"C {row['close']:.2f} V {row['volume']:,}")


if __name__ == "__main__":
    main()
