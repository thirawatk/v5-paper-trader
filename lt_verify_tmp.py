import json, urllib.request
from datetime import datetime, timezone

def fetch(t):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=6mo&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        d = json.loads(r.read())
    res = d["chart"]["result"][0]
    q = res["indicators"]["quote"][0]
    rows = []
    for i, ts in enumerate(res["timestamp"]):
        c = q["close"][i]
        if c is None:
            continue
        rows.append((datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d"),
                     q["open"][i], q["high"][i], q["low"][i], c, q["volume"][i]))
    return rows

rows = fetch("VXUS")
cl = [r[4] for r in rows]

def wilder_rsi(prices, p=14):
    gains = []; losses = []
    for i in range(1, len(prices)):
        ch = prices[i] - prices[i - 1]
        gains.append(max(ch, 0.0)); losses.append(abs(min(ch, 0.0)))
    ag = sum(gains[:p]) / p; al = sum(losses[:p]) / p
    for i in range(p, len(gains)):
        ag = (ag * (p - 1) + gains[i]) / p
        al = (al * (p - 1) + losses[i]) / p
    return 100 - 100 / (1 + ag / al) if al else 100

def cutler_rsi(prices, p=14):
    g = sum(max(prices[i] - prices[i-1], 0) for i in range(len(prices)-p, len(prices)))
    l = sum(abs(min(prices[i] - prices[i-1], 0)) for i in range(len(prices)-p, len(prices)))
    return 100 - 100 / (1 + g / l) if l else 100

print("bars:", len(rows), "last:", rows[-1][0])
print("Cutler RSI: %.1f | Wilder RSI: %.1f" % (cutler_rsi(cl), wilder_rsi(cl)))
print("last 12 bars (date open high low close volume):")
for r in rows[-12:]:
    print(f"  {r[0]} O{r[1]:.2f} H{r[2]:.2f} L{r[3]:.2f} C{r[4]:.2f} V{r[5]/1e6:.2f}M")
# min low last 25 bars
last25 = rows[-25:]
mn = min(last25, key=lambda r: r[3])
print("lowest low last25:", mn[0], mn[3], "close", mn[4])
# 21 Oct high
for r in rows:
    if r[0] == "2026-10-21":
        print("21 Oct:", r)
