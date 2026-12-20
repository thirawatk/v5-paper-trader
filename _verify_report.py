"""Verify breadth count + published arithmetic in daily_entry_report.md."""
import re

rows = []
for line in open('entry_monitor_report.md'):
    if not line.startswith('| '):
        continue
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(c) != 10 or not c[4].endswith('x'):
        continue
    try:
        px = float(c[1].replace('$','').replace(',',''))
        sma50 = float(c[6].replace('$','').replace(',',''))
    except ValueError:
        continue
    rows.append((c[0], px, sma50))

above = [r[0] for r in rows if r[1] >= r[2]]
below = [r for r in rows if r[1] < r[2]]
print(f"parsed={len(rows)} below_SMA50={len(below)} above={len(above)} -> {above}")
print(f"claim '12 of 15 below SMA50' -> {'OK' if len(below)==12 and len(rows)==15 else 'MISMATCH'}")

px, qty, cash, entry = 240.35, 10, 1922.0, 259.55
print(f"AMZN proceeds ${px*qty:,.2f} cash-after ${cash+px*qty:,.2f} loss ${(px-entry)*qty:,.2f} "
      f"1R ${(entry-249.33)*qty:.2f} R-mult {((px-entry)*qty)/((entry-249.33)*qty):.2f}")

print(f"BCC R@plan: TP1 {(85.20-78.65)/(78.65-74.30):.2f} TP2 {(88.40-78.65)/(78.65-74.30):.2f}")
print(f"BCC R@78.83: TP1 {(85.20-78.83)/(78.83-74.30):.2f} TP2 {(88.40-78.83)/(78.83-74.30):.2f}")
print(f"CNXN R: TP1 {(93.46-87.40)/(87.40-83.30):.2f} TP2 {(96.91-87.40)/(87.40-83.30):.2f}")
print(f"FBK R: TP1 {(55.08-54.05)/(54.05-53.20):.2f} TP2 {(55.63-54.05)/(54.05-53.20):.2f}")
print(f"DT R: TP1 {(63.45-62.60)/(62.60-57.10):.2f}")
print(f"ZS locked ${(210.57-150)*15:,.2f} ({(210.57/150-1)*100:.1f}%) giveback ${(237.83-210.57)*15:,.2f}")

txt = open('daily_entry_report.md').read()
for bad in ('None', 'nan', 'TODO', 'XXX', 'see the DB', 'placeholder'):
    if bad in txt:
        print(f"WARN token present: {bad}")
print(f"report chars={len(txt)} table_seps={txt.count('|---')} h2={txt.count(chr(10)+'## ')}")
