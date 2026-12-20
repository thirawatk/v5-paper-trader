import json, urllib.request

def fetch_yf(ticker, period="1y", interval="1d"):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range={period}&interval={interval}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read())
    result = data["chart"]["result"][0]
    q = result["indicators"]["quote"][0]
    closes, highs, lows, vols = q["close"], q["high"], q["low"], q["volume"]
    ts = result["timestamp"]
    return [(t, c, h, l, v) for t, c, h, l, v in zip(ts, closes, highs, lows, vols) if c is not None]

def rsi(cl, p=14):
    g = l = 0.0
    for i in range(len(cl) - p, len(cl)):
        ch = cl[i] - cl[i - 1]
        g += max(ch, 0); l += abs(min(ch, 0))
    return 100 - 100 / (1 + g / l) if l else 100

def ema(d, p):
    if len(d) < p: return d[-1]
    m = 2 / (p + 1); r = sum(d[:p]) / p
    for v in d[p:]: r = (v - r) * m + r
    return r

def sma(d, p): return sum(d[-p:]) / p if len(d) >= p else sum(d) / len(d)

for t in ["VOO", "VXUS"]:
    b = fetch_yf(t)
    c = [x[1] for x in b]; h = [x[2] for x in b]
    p = c[-1]; hi = max(h[-252:]) if len(h) >= 252 else max(h)
    atrv = []
    for i in range(max(1, len(b) - 14), len(b)):
        hh, ll, pc = b[i][2], b[i][3], b[i-1][1]
        atrv.append(max(hh - ll, abs(hh - pc), abs(ll - pc)))
    atr = sum(atrv) / len(atrv)
    print(f"{t}: price={p:.2f} chg={(p-c[-2])/c[-2]*100:+.2f}% rsi14={rsi(c):.1f} sma20={sma(c,20):.2f} sma50={sma(c,50):.2f} sma100={sma(c,100):.2f} ema200={ema(c,200):.2f} 52wh={hi:.2f} dd={(p-hi)/hi*100:.1f}% atr={atr:.2f} ({atr/p*100:.1f}%)")
    print("  last10:", " ".join(f"{x:.2f}" for x in c[-10:]))
    print("  20d ret: %.1f%%  60d ret: %.1f%%  120d ret: %.1f%%" % (
        (p / c[-21] - 1) * 100 if len(c) > 21 else 0,
        (p / c[-61] - 1) * 100 if len(c) > 61 else 0,
        (p / c[-121] - 1) * 100 if len(c) > 121 else 0))
    v = [x[4] for x in b if x[4]]
    if len(v) > 20:
        print("  vol last5 avg vs 20d avg: %.2fx" % ((sum(v[-5:]) / 5) / (sum(v[-20:]) / 20)))
    print("  dist to sma100: %+.1f%%  dist to ema200: %+.1f%%" % ((p / sma(c, 100) - 1) * 100, (p / ema(c, 200) - 1) * 100))
    lows = [x[3] for x in b][-252:]
    print("  52w low:", f"{min(lows):.2f}")
    print()
