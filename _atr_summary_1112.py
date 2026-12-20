"""Print a one-line-per-ticker summary from the volatility probe output."""

import json
import subprocess
import sys

PYTHON = "/usr/local/lib/hermes-agent/venv/bin/python3"
PROBE = "/root/.hermes/profiles/trader/scripts/_atr_probe_1112.py"


def load_snapshot():
    completed = subprocess.run([PYTHON, PROBE], capture_output=True, text=True, check=True)
    return json.loads(completed.stdout)


def format_row(ticker, row):
    if "error" in row:
        return f"{ticker}: ERROR {row['error']}"
    return (
        f"{ticker:5s} close={row['close']:>8.2f} atr14={row['atr14']:>7.2f} ({row['atr_pct']:>4.1f}%) "
        f"rsi={row['rsi14']:>5.1f} low5={row['low5']:>8.2f} low10={row['low10']:>8.2f} "
        f"low20={row['low20']:>8.2f} high10={row['high10']:>8.2f} high20={row['high20']:>8.2f} "
        f"sma20={row['sma20']:>8.2f} sma50={row['sma50']:>8.2f} vol={row['vol']/1e6:>5.2f}M "
        f"({row['vol']/row['volavg20']:.2f}x)"
    )


def main():
    snapshot = load_snapshot()
    for ticker, row in snapshot.items():
        print(format_row(ticker, row))
        if "bars" in row:
            print("      bars:", "; ".join(f"{b[0]} O{b[1]} H{b[2]} L{b[3]} C{b[4]} V{b[5]/1e6:.1f}M" for b in row["bars"]))


if __name__ == "__main__":
    sys.exit(main())
