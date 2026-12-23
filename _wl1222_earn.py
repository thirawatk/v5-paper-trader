import json, urllib.request, time
T = ["AVGO","TXN","VLO","ITRN","MTZ","GOOG","RDDT","FBK","ZBH","CLX","MRVL","ZS","AMZN"]
for t in T:
    url = f"https://query1.finance.yahoo.com/v10/finance/quoteSummary/{t}?modules=calendarEvents"
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            j = json.loads(r.read())
        res = j["quoteSummary"]["result"][0].get("calendarEvents",{})
        ed = res.get("earnings",{}).get("earningsDate",[])
        dates = [d.get("fmt") for d in ed] if ed else []
        print(f"{t:6} earnings: {dates}")
    except Exception as e:
        print(f"{t:6} ERR {e}")
    time.sleep(0.2)
