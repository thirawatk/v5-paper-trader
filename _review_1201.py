"""Pull fresh daily bars for the 01 Dec 2026 3-expert review.

TV primary via tv_feed.get_client(), Yahoo chart fallback.
Computes: last 8 bars OHLCV, SMA20/50/100, RSI (simple) and Wilder RSI14,
ATR14 (Wilder), 20d avg volume, volume ratio, 3-month high/low.
"""
import json
import urllib.request

from tv_feed import get_client
from tvDatafeed import Interval as TVInterval

TICKERS = {
    "GOOG": ["NASDAQ"], "GDDY": ["NYSE"], "AMZN": ["NASDAQ"],
    "ACMR": ["NASDAQ", "NYSE"], "CRWV": ["NASDAQ", "NYSE"],
    "GEV": ["NYSE", "NASDAQ"], "SPY": ["AMEX", "NYSE", "NASDAQ"],
    "VIX": ["CBOE", "INDEX"], "FBK": ["NYSE", "NASDAQ"], "WTM": ["NYSE"],
}

_tv = None


def tv_client():
    global _tv
    if _tv is None:
        _tv = get_client()
    return _tv


def yahoo_bars(sym, rng="6mo"):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}"
           f"?range={rng}&interval=1d")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        d = json.loads(resp.read())
    r = d["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    ts = r.get("timestamp", [])
    rows = []
    for i in range(len(ts)):
        if q["close"][i] is None:
            continue
        rows.append({
            "t": ts[i], "o": q["open"][i], "h": q["high"][i],
            "l": q["low"][i], "c": q["close"][i], "v": q["volume"][i],
        })
    return rows


def tv_bars(sym, exch_list, n=130):
    for ex in exch_list:
        try:
            df = tv_client().get_hist(symbol=sym, exchange=ex,
                                      interval=TVInterval.in_daily, n_bars=n)
        except Exception:
            df = None
        if df is not None and not df.empty:
            df = df.dropna(subset=["open", "high", "low", "close", "volume"])
            if len(df) < 30:
                continue
            return [{
                "t": int(t.timestamp()), "o": float(r["open"]),
                "h": float(r["high"]), "l": float(r["low"]),
                "c": float(r["close"]), "v": float(r["volume"]),
            } for t, r in df.iterrows()]
    return None


def get_bars(sym):
    rows = tv_bars(sym, TICKERS.get(sym, ["NASDAQ", "NYSE"]))
    src = "TV"
    if not rows:
        rows = yahoo_bars(sym)
        src = "YH"
    return rows, src


def sma(vals, n):
    return sum(vals[-n:]) / n if len(vals) >= n else None


def rsi_simple(closes, n=14):
    if len(closes) < n + 1:
        return None
    g = l = 0.0
    for i in range(len(closes) - n, len(closes)):
        ch = closes[i] - closes[i - 1]
        g += max(ch, 0.0)
        l += abs(min(ch, 0.0))
    ag, al = g / n, l / n
    if al == 0:
        return 100.0
    return 100 - 100 / (1 + ag / al)


def rsi_wilder(closes, n=14):
    if len(closes) < n + 1:
        return None
    g = l = 0.0
    for i in range(1, n + 1):
        ch = closes[i] - closes[i - 1]
        g += max(ch, 0.0)
        l += abs(min(ch, 0.0))
    ag, al = g / n, l / n
    for i in range(n + 1, len(closes)):
        ch = closes[i] - closes[i - 1]
        ag = (ag * (n - 1) + max(ch, 0.0)) / n
        al = (al * (n - 1) + abs(min(ch, 0.0))) / n
    if al == 0:
        return 100.0
    return 100 - 100 / (1 + ag / al)


def atr_wilder(rows, n=14):
    if len(rows) < n + 1:
        return None
    trs = []
    for i in range(1, len(rows)):
        h, l, pc = rows[i]["h"], rows[i]["l"], rows[i - 1]["c"]
        trs.append(max(h - l, abs(h - pc), abs(l - pc)))
    a = sum(trs[:n]) / n
    for tr in trs[n:]:
        a = (a * (n - 1) + tr) / n
    return a


def pct(a, b):
    return (a / b - 1) * 100 if b else float("nan")


def print_report(rows, sym, src):
    closes = [r["c"] for r in rows]
    vols = [r["v"] for r in rows]
    cur = closes[-1]
    prev = closes[-2]
    s20, s50, s100 = sma(closes, 20), sma(closes, 50), sma(closes, 100)
    rs, rw = rsi_simple(closes), rsi_wilder(closes)
    atr = atr_wilder(rows)
    av20 = sma(vols, 20)
    hi3m = max(r["h"] for r in rows[-66:])
    lo3m = min(r["l"] for r in rows[-66:])
    vol_ratio = f"{vols[-1] / av20:.2f}x" if av20 else "n/a"
    print(f"\n=== {sym} [{src}] last={cur:,.2f} prev={prev:,.2f} chg={pct(cur, prev):+.2f}%")
    print(f"  SMA20={s20:,.2f} SMA50={s50 if s50 else 0:,.2f} "
          f"SMA100={s100 if s100 else 0:,.2f} | RSI_s={rs:.1f} RSI_W={rw:.1f} "
          f"| ATR14={atr:,.2f} ({atr / cur * 100:.1f}%) | vol={vol_ratio}")
    print(f"  3M range: {lo3m:,.2f} - {hi3m:,.2f}")
    for r in rows[-8:]:
        rng = r["h"] - r["l"]
        closepos = ((r["c"] - r["l"]) / rng * 100) if rng else 0
        vr = f"{r['v'] / av20:>4.2f}x" if av20 else " n/a "
        print(f"   {r['t']:>11} O{r['o']:>9,.2f} H{r['h']:>9,.2f} "
              f"L{r['l']:>9,.2f} C{r['c']:>9,.2f} "
              f"({closepos:>3.0f}% close, {vr}, "
              f"{rng / atr if atr else 0:>4.2f} ATR)")


def main():
    for sym in TICKERS:
        try:
            rows, src = get_bars(sym)
        except Exception as e:
            print(f"{sym}: FETCH FAIL {e}")
            continue
        if not rows or len(rows) < 30:
            print(f"{sym}: insufficient data ({len(rows) if rows else 0})")
            continue
        print_report(rows, sym, src)


if __name__ == "__main__":
    main()

