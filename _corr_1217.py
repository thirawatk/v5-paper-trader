import json

data = json.load(open("_bars_1217.json"))
tick = ["HAYW", "SIGI", "AMPH", "IPAR", "SPY"]

def corr(a, b):
    n = min(len(a), len(b))
    a, b = a[-n:], b[-n:]
    ma = sum(a) / n
    mb = sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    da = sum((x - ma) ** 2 for x in a) ** 0.5
    db = sum((y - mb) ** 2 for y in b) ** 0.5
    return num / (da * db) if da and db else float("nan")

print("Pairwise 10-session return correlation:")
for i in range(len(tick)):
    for j in range(i + 1, len(tick)):
        c = corr(data[tick[i]]["ret10"], data[tick[j]]["ret10"])
        print(f"  {tick[i]}~{tick[j]}: {c:+.2f}")
print()
print("10d returns:")
for t in tick:
    r = data[t]["ret10"]
    tot = (r[-1] + 1) * 0 + (data[t]["last"]["close"] / data[t]["bars_last12"][0]["close"] - 1) * 100
    print(f"  {t}: {tot:+.2f}% since 12-bar start | daily: {[round(x*100,2) for x in r]}")
