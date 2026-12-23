#!/usr/bin/env python3
"""Kill-level and gate status at the live intraday marks — 21:30 ICT 22 Dec 2026.

Reads the latest approved levels from the 22 Dec 04:30 panel and reports, for
each core name, whether the live mark has already crossed the invalidation,
and how far the entry gate sits from spot.
"""
import yfinance as yf

# Levels approved by the 04:30 ICT 3-expert panel on 22 Dec 2026.
# kill=None means the panel set no invalidation for that name.
APPROVED_LEVELS = {
    "GOOG": {"gate": 292.66, "stop": 271.60, "tp1": 295.77, "kill": 284.36},
    "AMZN": {"gate": 270.20, "stop": 253.87, "tp1": 275.34, "kill": 256.28},
    "MRVL": {"gate": 179.65, "stop": 158.77, "tp1": 207.03, "kill": 164.62},
    "FBK": {"gate": 44.55, "stop": 42.54, "tp1": 46.30, "kill": 42.54},
    "MKSI": {"gate": 213.27, "stop": 191.56, "tp1": 216.40, "kill": 203.36},
    "ACMR": {"gate": 41.03, "stop": 35.72, "tp1": 41.58, "kill": 35.72},
    "AMKR": {"gate": 33.56, "stop": 28.94, "tp1": 36.85, "kill": 30.98},
    "RDDT": {"gate": 114.02, "stop": 110.90, "tp1": 164.94, "kill": 107.84},
    "GEV": {"gate": None, "stop": 776.63, "tp1": 1052.78, "kill": 813.61},
    "CRWV": {"gate": 52.05, "stop": 45.49, "tp1": 58.72, "kill": None},
}


def live_price(ticker: str) -> float:
    """Return the latest intraday price from a daily-bar fetch."""
    frame = yf.Ticker(ticker).history(period="5d", interval="1d")
    return float(frame["Close"].iloc[-1])


def main() -> None:
    print(f"{'ticker':<7}{'live':>10}{'gate':>10}{'to_gate%':>10}"
          f"{'kill':>10}{'status':>12}")
    for name, lv in APPROVED_LEVELS.items():
        live = live_price(name)
        gate = lv["gate"]
        gap = "n/a" if gate is None else f"{(gate / live - 1) * 100:+.2f}%"
        kill = lv["kill"]
        kill_col = "n/a" if kill is None else f"{kill:.2f}"
        if kill is None:
            status = "no kill"
        elif live < kill:
            status = "KILL BREACHED"
        else:
            status = "kill intact"
        gate_col = "n/a" if gate is None else f"{gate:.2f}"
        print(f"{name:<7}{live:>10.2f}{gate_col:>10}{gap:>10}"
              f"{kill_col:>10}{status:>14}")


if __name__ == "__main__":
    main()
