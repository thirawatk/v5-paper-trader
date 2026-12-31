import json,urllib.request
from datetime import datetime,timezone,timedelta
URL="https://scanner.tradingview.com/america/scan"
body={"filter":[{"left":"name","operation":"in_range","right":["CLX","CLX"]}],
"options":{"lang":"en"},"markets":["america"],
"columns":["name","close","RSI","Stoch.K","ATR","SMA20","SMA50","SMA200","SMA100","EMA200"],
"range":[0,10]}
req=urllib.request.Request(URL,data=json.dumps(body).encode(),headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"},method="POST")
print(urllib.request.urlopen(req,timeout=60).read().decode()[:800])
