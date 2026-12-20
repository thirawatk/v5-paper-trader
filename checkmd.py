import re
lines = open("daily_entry_report.md").read().splitlines()
block = []
def check(block):
    if len(block) < 3: return
    counts = [l.count("|") for l in block]
    if len(set(counts)) > 1:
        print("BAD TABLE at line", block[0][0], counts)
for i, l in enumerate(lines, 1):
    if l.strip().startswith("|"):
        block.append((i, l))
    else:
        check(block); block = []
check(block)
print("rows:", len(lines), "table lines:", sum(1 for l in lines if l.strip().startswith("|")))
print("placeholder hits:", sum(1 for l in lines if "PLACEHOLDER" in l.upper() or "see the DB" in l))
