import json

d = json.load(open("_bars_1217.json"))
# Structural's best-effort (what a BET would have used) — all three experts said no.
for t in ["HAYW", "SIGI", "AMPH", "IPAR"]:
    b = d[t]
    print(t, "px", b["last"]["close"], "atr", b["atr14"], "sma20", b["sma20"], "sma50", b["sma50"], "20dL", b["low20"], "20dH", b["high20"])
