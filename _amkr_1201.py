"""AMKR bars for the 01 Dec 2026 expert panel."""
import sys

sys.path.insert(0, "/root/.hermes/profiles/trader/scripts")

from _review_1201 import get_bars, sma, rsi_simple, rsi_wilder, atr_wilder, pct  # noqa: E402

rows, src = get_bars("AMKR")
closes = [r["c"] for r in rows]
vols = [r["v"] for r in rows]
cur, prev = closes[-1], closes[-2]
s20, s50, s100 = sma(closes, 20), sma(closes, 50), sma(closes, 100)
atr = atr_wilder(rows)
av20 = sma(vols, 20)
print(f"AMKR [{src}] last={cur:,.2f} prev={prev:,.2f} chg={pct(cur, prev):+.2f}%")
print(f"SMA20={s20:,.2f} SMA50={s50:,.2f} SMA100={s100:,.2f} "
      f"RSI_s={rsi_simple(closes):.1f} RSI_W={rsi_wilder(closes):.1f} "
      f"ATR14={atr:,.2f} ({atr / cur * 100:.1f}%) vol={vols[-1] / av20:.2f}x")
print(f"3M range: {min(r['l'] for r in rows[-66:]):,.2f} - "
      f"{max(r['h'] for r in rows[-66:]):,.2f}")
for r in rows[-8:]:
    rng = r["h"] - r["l"]
    closepos = (r["c"] - r["l"]) / rng * 100 if rng else 0
    print(f"{r['t']:>11} O{r['o']:>8,.2f} H{r['h']:>8,.2f} L{r['l']:>8,.2f} "
          f"C{r['c']:>8,.2f} ({closepos:>3.0f}% close, "
          f"{r['v'] / av20:>4.2f}x, {rng / atr:>4.2f} ATR)")
