import json, urllib.request
url="https://query1.finance.yahoo.com/v8/finance/chart/SPY?range=1y&interval=1d"
req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
j=json.loads(urllib.request.urlopen(req,timeout=45).read())
r=j["chart"]["result"][0]; q=r["indicators"]["quote"][0]
cl=[x for x in q["close"] if x]; 
px=cl[-1]
sma20=sum(cl[-20:])/20; sma50=sum(cl[-50:])/50; sma100=sum(cl[-100:])/100; sma200=sum(cl[-200:])/200
last_o=q["open"][-1]; last_h=q["high"][-1]; last_l=q["low"][-1]; last_v=q["volume"][-1]
v30=sum(x for x in q["volume"][-31:-1] if x)/30
cl_=(px-last_l)/(last_h-last_l)*100
print(f"SPY close {px:.2f} chg {(px/cl[-2]-1)*100:+.2f}% | SMA20 {sma20:.2f} ({'above' if px>sma20 else 'BELOW'} {(px/sma20-1)*100:+.2f}%) | SMA50 {sma50:.2f} ({(px/sma50-1)*100:+.2f}%) | SMA100 {sma100:.2f} ({(px/sma100-1)*100:+.2f}%) | SMA200 {sma200:.2f} ({(px/sma200-1)*100:+.2f}%)")
print(f"closeLoc {cl_:.1f}% vol {last_v/v30:.2f}x | range {last_h-last_l:.2f}")
# last 6 bars
for i in range(-6,0):
    print(f"  close {cl[i]:.2f} chg {(cl[i]/cl[i-1]-1)*100:+.2f}%")
