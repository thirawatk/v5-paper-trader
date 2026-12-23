import json, urllib.request
T = ["AVGO","TXN","VLO","ITRN","MTZ","GOOG","RDDT","FBK","ZBH","CLX","MRVL","ZS","AMZN","CLX","PATK","PNR"]
body = {"symbols":{"tickers":["NASDAQ:"+t for t in T],"query":{"types":[]}},
 "columns":["name","earnings.release_date","earnings.period_end_date","earnings.release_time","price_earnings_ttm","earnings.est_eps_next","eps_surprise_fq","Recommend.All","relative_volume_10d_calc"],
 "options":{"lang":"en"},"markets":["america"]}
req = urllib.request.Request("https://scanner.tradingview.com/america/scan", data=json.dumps(body).encode(),
  headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=60) as r:
    data = json.loads(r.read()).get("data",[])
cols=["name","earn_rel","earn_period","earn_time","pe_ttm","eps_next","eps_surp","recomm","relvol10"]
for row in data:
    d=row["d"]; r=dict(zip(cols,d))
    print(f"{r['name']:6} earn={r['earn_rel']} period={r['earn_period']} time={r['earn_time']} PE={r['pe_ttm']} rec={r['recomm']} relvol10={r['relvol10']}")
