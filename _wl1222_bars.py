import json, urllib.request, time

TICKERS = ["GOOG","RDDT","GDDY","ZS","BCC","FBK","AMZN","MRVL","GEV","WTM","ITRN","NVDA",
           "CLX","PATK","ZBH","PNR","MKSI","ON","DXPE","MTZ","GFS","MCHP","ADI","TXN","VLO","AVGO","CRWV"]

def fetch(t):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1y&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=45) as r:
        j = json.loads(r.read())
    res = j["chart"]["result"][0]
    ts = res["timestamp"]
    q = res["indicators"]["quote"][0]
    bars = []
    for i in range(len(ts)):
        o,h,l,c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
        v = q["volume"][i]
        if None in (o,h,l,c): continue
        bars.append({"t": ts[i], "o":o, "h":h, "l":l, "c":c, "v":v or 0})
    return bars

out = {}
for t in TICKERS:
    try:
        b = fetch(t)
        out[t] = b
        print(t, len(b), b[-1])
    except Exception as e:
        print("ERR", t, e)
    time.sleep(0.25)
json.dump(out, open("_wl1222_bars.json","w"))
