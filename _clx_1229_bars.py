"""Pull 6mo daily OHLCV for a ticker + Wilder RSI/ATR seeded on full history.
Emits: last12 bars, close location %, vol ratio, SMAs, EMA200, 6m/20d extremes,
ATR(14), RSI(14) Wilder, 10d returns."""
import datetime, json, sys, urllib.request

URL = "https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=6mo&interval=1d"
UA = "Mozilla/5.0 (X11; Linux x86_64)"


def fetch(ticker):
    req = urllib.request.Request(URL.format(t=ticker), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def bars_of(payload):
    res = payload["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    out = []
    for i, ts in enumerate(res["timestamp"]):
        o, h, l, c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
        if None in (o, h, l, c):
            continue
        out.append({"date": datetime.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d"),
                    "open": round(o, 2), "high": round(h, 2), "low": round(l, 2),
                    "close": round(c, 2), "volume": q["volume"][i] or 0})
    return out


def wilder_rsi(closes, period=14):
    if len(closes) < period + 1:
        return None
    gains = [max(c - p, 0.0) for p, c in zip(closes[:-1], closes[1:])]
    losses = [max(p - c, 0.0) for p, c in zip(closes[:-1], closes[1:])]
    ag = sum(gains[:period]) / period
    al = sum(losses[:period]) / period
    for g, l in zip(gains[period:], losses[period:]):
        ag = (ag * (period - 1) + g) / period
        al = (al * (period - 1) + l) / period
    if al == 0:
        return 100.0
    return 100.0 - 100.0 / (1.0 + ag / al)


def wilder_atr(bars, period=14):
    trs = []
    for prev, cur in zip(bars[:-1], bars[1:]):
        trs.append(max(cur["high"] - cur["low"],
                       abs(cur["high"] - prev["close"]),
                       abs(cur["low"] - prev["close"])))
    if len(trs) < period:
        return None
    atr = sum(trs[:period]) / period
    for tr in trs[period:]:
        atr = (atr * (period - 1) + tr) / period
    return atr


def main(ticker):
    bars = bars_of(fetch(ticker))
    closes = [b["close"] for b in bars]
    atr = wilder_atr(bars)
    last = bars[-1]
    rng = last["high"] - last["low"]
    loc = (last["close"] - last["low"]) / rng * 100 if rng else 0
    avg_vol = sum(b["volume"] for b in bars[-20:]) / 20
    vol_ratio = last["volume"] / avg_vol if avg_vol else 0
    ret10 = [(closes[i] / closes[i - 10] - 1) * 100 for i in range(len(closes) - 9, len(closes))]
    out = {
        "ticker": ticker, "bars_used": len(bars), "last_date": last["date"],
        "last": last, "prev_close": bars[-2]["close"],
        "chg_pct": (last["close"] / bars[-2]["close"] - 1) * 100,
        "close_loc_pct": loc, "vol_ratio": vol_ratio,
        "atr14": atr, "atr_pct": atr / last["close"] * 100,
        "rsi_wilder": wilder_rsi(closes),
        "sma20": sum(closes[-20:]) / 20, "sma50": sum(closes[-50:]) / 50,
        "sma100": sum(closes[-100:]) / 100,
        "ema200": None,
        "high6m": max(b["high"] for b in bars), "low6m": min(b["low"] for b in bars),
        "high20": max(b["high"] for b in bars[-20:]), "low20": min(b["low"] for b in bars[-20:]),
        "bars_last12": bars[-12:], "ret10": ret10,
        "sum_ohcl_last5": bars[-5:],
    }
    # EMA200 seeded on full available history
    k = 2 / 201
    ema = closes[0]
    for c in closes[1:]:
        ema = c * k + ema * (1 - k)
    out["ema200"] = ema
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    t = sys.argv[1] if len(sys.argv) > 1 else "CLX"
    main(t)
