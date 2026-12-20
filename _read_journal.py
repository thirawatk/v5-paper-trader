import json, os
SCRIPT_DIR = "/root/.hermes/profiles/trader/scripts"

for f in ["trade_journal.json", "planned_trades.json"]:
    p = os.path.join(SCRIPT_DIR, f)
    if os.path.exists(p):
        try:
            d = json.load(open(p))
            print("###", f, type(d).__name__)
            print(json.dumps(d, indent=1)[:3000])
        except Exception as e:
            print("###", f, "PARSE ERR", e)
    else:
        print("###", f, "MISSING")

# also grep for planned trades mention
for f in os.listdir(SCRIPT_DIR):
    if "plan" in f.lower() and f.endswith(".json"):
        print("PLANFILE:", f)
