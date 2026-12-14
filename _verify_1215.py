"""Check the scan's level formula against real bars, and confirm the sizing-constraint conflict."""
import json

data = json.load(open("_bars_1215.json"))
LEVELS = {
    "KIM": (24.04, 25.88), "TGT": (152.32, 176.05), "SIGI": (95.20, 106.27),
    "CROX": (133.90, 160.95), "OGE": (48.16, 51.92), "PSA": (312.44, 339.94),
    "RYAN": (42.61, 50.17),
}
print(f"{'Ticker':<6}{'px':>9}{'stop':>9}{'R%':>7}{'ATRx':>7}{'TP2':>9}{'R1':>7}{'p_be':>8}{'sh@1%':>7}{'notion':>9}{'capsh':>6}")
for ticker, (stop, tp2) in LEVELS.items():
    b = data[ticker]
    px = b["last"]["close"]
    atr = b["atr14"]
    risk = px - stop
    r1 = (tp2 - px) / risk
    p_be = 1 / (1 + r1)
    sh = int(107 // risk)
    notion = sh * px
    cap_sh = int(375 // px)
    print(f"{ticker:<6}{px:>9.2f}{stop:>9.2f}{risk/px*100:>6.2f}%{risk/atr:>7.2f}"
          f"{tp2:>9.2f}{r1:>7.2f}{p_be*100:>7.1f}%{sh:>7}{notion:>9.0f}{cap_sh:>6}")

print("\nScan formula check: is every stop exactly 2.00 ATR and every TP2 2.5 ATR?")
for ticker, (stop, tp2) in LEVELS.items():
    b = data[ticker]
    px = b["last"]["close"]
    atr = b["atr14"]
    print(f"  {ticker:<5} stop={(px-stop)/atr:.2f} ATR   tp2={(tp2-px)/atr:.2f} ATR  "
          f"tp1_implied@{px+1.25*(px-stop):.2f}")

print("\nLast bar close location vs 'is there a green trigger printed'?")
for ticker in LEVELS:
    b = data[ticker]
    last, prev = b["last"], b["bars_last10"][-2]
    green = last["close"] > last["open"]
    up = last["close"] > prev["close"]
    print(f"  {ticker:<5} close={last['close']:.2f} open={last['open']:.2f} "
          f"green={green} dayup={up} CLV={b['close_loc_pct']}% vol={b['vol_ratio']}x")
