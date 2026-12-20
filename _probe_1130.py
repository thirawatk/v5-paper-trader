#!/usr/bin/env python3
"""30 Nov FULL-mode probe: last bars + indicator snapshot for actionable names."""
import sys, json, urllib.request, datetime

sys.path.insert(0, '/root/.hermes/profiles/trader/scripts')
import monitor_entries as me


def yahoo_bars(sym, rng="6mo"):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range={rng}&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        p = json.loads(r.read())
    res = p["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    out = []
    for i, ts in enumerate(res["timestamp"]):
        c = q["close"][i]
        if c is None:
            continue
        out.append(dict(
            date=datetime.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d"),
            o=q["open"][i], h=q["high"][i], l=q["low"][i], c=c, v=q["volume"][i],
        ))
    return out


KEYS = ["price", "chg_pct", "rsi14", "stoch_k", "macd_hist", "vol_ratio", "regime",
        "sma20", "sma50", "sma100", "atr14", "atr_pct", "fib_786", "fib_618", "fib_50",
        "fib_382", "high_3m", "low_3m", "green_streak", "red_days_5", "green_days_5",
        "above_sma20", "below_sma20", "above_sma50", "below_sma50"]

for t in ["GDDY", "GEV", "ACMR", "CRWV", "FBK", "AMZN", "WTM"]:
    a = me.analyze_ticker(t)
    if not a:
        print(f"\n=== {t} === ANALYZE FAILED")
        continue
    print(f"\n=== {t} ===")
    for k in KEYS:
        if k in a:
            print(f"  {k}: {a[k]}")

for t in ["GDDY", "GEV", "ACMR", "CRWV", "FBK"]:
    d = me.fetch_tv_chart(t, "6mo", "1d")
    if not d:
        print(f"\n--- {t} bars --- TV FAIL")
        continue
    closes, highs, lows, volumes, ts, meta = me.extract_series(d)
    avg20 = sum(volumes[-20:]) / 20 if len(volumes) >= 20 else 1
    print(f"\n--- {t} last 8 bars (TV) ---")
    for i in range(max(0, len(closes) - 8), len(closes)):
        dt = datetime.datetime.utcfromtimestamp(ts[i]).strftime("%Y-%m-%d")
        rng_ = highs[i] - lows[i]
        pos = (closes[i] - lows[i]) / rng_ * 100 if rng_ else 0
        print(f"{dt} H{highs[i]:.2f} L{lows[i]:.2f} C{closes[i]:.2f} vol{volumes[i]/avg20:.2f}x closepos {pos:.0f}%")

for sym in ["SPY", "^VIX"]:
    try:
        bars = yahoo_bars(sym, "3mo")
    except Exception as exc:
        print(f"\n{sym} FETCH FAIL {exc}")
        continue
    print(f"\n{sym} last 5:", [(b["date"], round(b["c"], 2)) for b in bars[-5:]])
    if len(bars) >= 20:
        print(f"  SMA20 {sum(b['c'] for b in bars[-20:])/20:.2f} | 3M high {max(b['h'] for b in bars):.2f} | 3M low {min(b['l'] for b in bars):.2f}")
