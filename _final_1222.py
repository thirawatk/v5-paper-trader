import json
c = json.load(open("_wl1222_calc.json")); d={r["t"]:r for r in c}
b = json.load(open("_wl1222_bars.json"))

def geom(t, entry, stop, tp1, tp2, label):
    risk = entry-stop
    r1=(tp1-entry)/risk; r2=(tp2-entry)/risk
    atr=d[t]["atr"]
    print(f"{t:5} {label:28} E {entry:8.2f} S {stop:7.2f} risk {risk:6.2f} ({risk/atr:.2f}ATR) TP1 {tp1:8.2f} R1 {r1:5.2f} p_be {1/(1+r1)*100:5.1f}% TP2 {tp2:8.2f} R2 {r2:5.2f}")

print("=== AVGO ===")
geom("AVGO",403.01,389.85,416.17,429.33,"bar-low stop")
geom("AVGO",403.05,367.95,438.15,473.25,"SOS-low stop")
print("=== TXN ===")
geom("TXN",300.40,292.55,308.25,316.10,"bar-low stop")
geom("TXN",300.40,284.25,316.55,332.70,"SOS-2 low")
print("=== VLO ===")
geom("VLO",363.05,353.57,372.53,382.01,"bar-low stop")
print("=== CLX ===")
geom("CLX",110.61,101.57,119.65,128.69,"SMA50/20d-low stop")
geom("CLX",110.61,104.37,116.85,123.09,"bar-low stop")
print("=== ZBH ===")
geom("ZBH",104.36,101.82,106.90,109.44,"20d low stop")
geom("ZBH",104.36,99.00,109.72,115.08,"SMA100 stop")
print()
print("=== SIZING (4% cap $293.07) ===")
for t,e in [("AVGO",403.01),("TXN",300.40),("VLO",363.05),("CLX",110.61),("ZBH",104.36),("ITRN",52.91),("MTZ",192.97)]:
    sh=int(293.07//e)
    print(f"{t:5} entry {e:8.2f} -> {sh} shares = ${sh*e:7.2f} ({sh*e/293.07*100:5.1f}% of cap)")
print()
print("=== 52w / 20d levels sanity ===")
for t in ["AVGO","TXN","VLO","CLX","ZBH"]:
    r=d[t]; print(f"{t}: 20dH {r['hi20']} 20dL {r['lo20']} 52wH {r['hi52']} 52wL {r['lo52']} ATR {r['atr']} RSI {r['rsi']} cLoc {r['closeLoc']} volx {r['volx']}")
