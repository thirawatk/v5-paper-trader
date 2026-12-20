import json, re
p = "/root/.hermes/profiles/trader/scripts/trade_journal.json"
d = json.load(open(p))
for t in d.get("trades", []):
    if t.get("ticker") == "AMZN":
        print(json.dumps(t, indent=1))

# look for capital / risk settings
import os
sd = "/root/.hermes/profiles/trader/scripts"
for f in ["monitor_entries.py", "config.json", "swing_config.json", "risk_config.json"]:
    fp = os.path.join(sd, f)
    if not os.path.exists(fp):
        continue
    txt = open(fp, errors="ignore").read()
    hits = [l for l in txt.splitlines() if re.search(r"(capital|risk_?\$|RISK|account)", l, re.I) and "def " not in l]
    print("=== ", f, len(hits), "hits")
    for h in hits[:25]:
        print("   ", h.strip()[:160])
