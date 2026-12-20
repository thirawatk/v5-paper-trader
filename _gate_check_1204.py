"""Check the SPY regime gate and the AMZN pullback zone against live prices."""
import json
import urllib.request

USER_AGENT = {"User-Agent": "Mozilla/5.0"}
SPY_GATE = 732.71
AMZN_PULLBACK_ZONE = (255.50, 259.47)
AMZN_STOP = 251.15


def closes_for(ticker, days=60):
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        f"?range={days}d&interval=1d"
    )
    request = urllib.request.Request(url, headers=USER_AGENT)
    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.load(response)["chart"]["result"][0]
    return [c for c in result["indicators"]["quote"][0]["close"] if c]


def main():
    spy = closes_for("SPY")
    print(f"SPY current {spy[-1]:.2f} | SMA20 {sum(spy[-20:]) / 20:.2f} "
          f"| SMA50 {sum(spy[-50:]) / 50:.2f}")
    print(f"SPY gate {SPY_GATE:.2f} -> "
          f"{(spy[-1] / SPY_GATE - 1.0) * 100.0:+.2f}% "
          f"({'CLEAR' if spy[-1] > SPY_GATE else 'BELOW — GATE FAILS'})")

    amzn = closes_for("AMZN")
    price = amzn[-1]
    zone_low, zone_high = AMZN_PULLBACK_ZONE
    print(f"\nAMZN current {price:.2f} | last close {amzn[-2]:.2f}")
    print(f"pullback zone {zone_low:.2f}-{zone_high:.2f} -> "
          f"price is {'INSIDE zone' if zone_low <= price <= zone_high else 'OUTSIDE'}")
    print(f"stop {AMZN_STOP:.2f} -> "
          f"{(price / AMZN_STOP - 1.0) * 100.0:+.2f}% buffer "
          f"({'INTACT' if price > AMZN_STOP else 'VIOLATED'})")


if __name__ == "__main__":
    main()
