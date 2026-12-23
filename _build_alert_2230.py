#!/usr/bin/env python3
"""Build the FAST-mode entry monitor alert md from the latest monitor report.

Reads the 27-row snapshot table that monitor_entries.py just wrote, joins it
against the gate levels from the 04:30 3-expert review, and emits
entry_monitor_alert.md with a summary table plus pending decisions.
"""
import re
from pathlib import Path

SCRIPTS = Path("/root/.hermes/profiles/trader/scripts")
REPORT = SCRIPTS / "entry_monitor_report.md"
OUT = SCRIPTS / "entry_monitor_alert.md"

# Ticker -> (verdict, entry/trigger text, stop, tp). Levels are the
# authoritative gates from the 23 Dec 04:30 three-expert panel.
GATES = {
    "GOOG": ("⏳ MONITOR", "close > $292.66 on ≥1.5x", "$282.56", "$295.77"),
    "RDDT": ("🟢 UPTREND", "close > $116.67 on ≥1.2x", "$110.38", "$130.00"),
    "GDDY": ("ARMED", "close > $106.85 on ≥1.2x, closeLoc ≥66.7%", "$101.00", "$114.00"),
    "AMZN": ("⏳ MONITOR", "close > $273.00 on ≥1.2x", "$267.03", "$285.00"),
    "CRWV": ("⏳ MONITOR", "reclaim $55.84 on ≥1.1x", "$50.40", "$65.30"),
    "NVDA": ("DOWNTREND", "close > $141.72 on ≥1.2x", "$133.89", "$160.00"),
    "NVDU": ("DOWNTREND", "— (2x NVDA, one bet with NVDA)", "—", "—"),
    "FBK": ("DOWNTREND", "spring: wick < $42.54 close > $43.21 on ≥0.9x", "$42.54", "$46.50"),
    "AMKR": ("🔴 WAIT", "close > $33.56 on ≥1.4x", "$28.94", "$36.85"),
    "ACMR": ("🔴 WAIT", "close > $41.03 on ≥1.2x", "$35.72", "$41.58"),
    "MRVL": ("DOWNTREND", "close > $176.92 on ≥1.2x", "$157.47", "$207.03"),
    "MKSI": ("DOWNTREND", "close > $213.27 on ≥1.5x (plan retired)", "$191.89", "$216.40"),
    "GEV": ("⚠️ BOUNCE", "1 sh = $799 vs $293 cap → 0 sh", "—", "—"),
    "ZS": ("UPTREND", "— no setup", "—", "—"),
    "BCC": ("DOWNTREND", "— no setup", "—", "—"),
    "OPEN": ("BOUNCE", "open_break_alert job: ≤$1.09 / ≥$1.44", "—", "—"),
    "WTM": ("DOWNTREND", "— no setup", "—", "—"),
    "ITRN": ("UPTREND", "— no setup", "—", "—"),
    "ON": ("sleeve", "sleeve position (job 6282d2f46c82)", "$66.45", "$76.57"),
    "DXPE": ("sleeve", "sleeve position (job 6282d2f46c82)", "$152.34", "$177.09"),
    "MTZ": ("watch only", "—", "—", "—"),
    "GFS": ("watch only", "—", "—", "—"),
    "MCHP": ("watch only", "—", "—", "—"),
    "ADI": ("watch only", "—", "—", "—"),
    "TXN": ("watch only", "—", "—", "—"),
    "VLO": ("watch only", "—", "—", "—"),
    "AVGO": ("watch only", "—", "—", "—"),
}

# Price levels that gate an entry; the status column measures distance to them.
GATE_LEVEL = {
    "GOOG": 292.66, "RDDT": 116.67, "GDDY": 106.85, "AMZN": 273.00,
    "CRWV": 55.84, "NVDA": 141.72, "AMKR": 33.56, "ACMR": 41.03,
    "MRVL": 176.92, "MKSI": 213.27, "GEV": 809.64, "FBK": 42.54,
}
SPRING_TICKERS = {"FBK"}
SLEEVE_TICKERS = {"ON", "DXPE"}
UNTRADEABLE = {"GEV"}


def parse_snapshot(report_text: str) -> list[list[str]]:
    """Pull the 10-column watchlist table out of the monitor report."""
    rows = []
    for line in report_text.splitlines():
        if not line.startswith("| ") or "$" not in line:
            continue
        if "Ticker" in line or "---" in line:
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) == 10:
            rows.append(cells)
    return rows


def status_for(ticker: str, price: float, stop_text: str) -> str:
    """One-line disposition for the summary table's Status column."""
    gate = GATE_LEVEL.get(ticker)
    if gate is not None and ticker not in SPRING_TICKERS:
        return f"{(gate / price - 1) * 100:.2f}% from gate — no action"
    if ticker in SPRING_TICKERS:
        return f"{(price / gate - 1) * 100:.2f}% above the spring trigger — no action"
    if ticker in SLEEVE_TICKERS:
        stop = float(stop_text.replace("$", "").replace(",", ""))
        return f"sleeve: {(price / stop - 1) * 100:.2f}% above SL"
    if ticker in UNTRADEABLE:
        return "untradeable at cap"
    return "no action"


def build_table(rows: list[list[str]]) -> list[str]:
    table = [
        "| Ticker | Price | Δ% | RSI | Vol | Verdict | Entry / Trigger | Stop | TP | Status |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for ticker, price_s, chg, rsi, vol, *_rest in rows:
        price = float(price_s.replace("$", "").replace(",", ""))
        verdict, trigger, stop, tp = GATES.get(ticker, ("watch only", "—", "—", "—"))
        status = status_for(ticker, price, stop)
        table.append(
            f"| {ticker} | {price_s} | {chg} | {float(rsi):.1f} | {vol} | {verdict} "
            f"| {trigger} | {stop} | {tp} | {status} |"
        )
    return table


def build_narrative() -> list[str]:
    return [
        "**Book: FLAT — 0 positions, cash $7,326.71.** 1% risk unit $73.27 · 4% cap $293.07. Exit signals: **0** (no open positions).",
        "**Sleeve (job 6282d2f46c82 owns these — informational only):** capital $1,014.39, peak $1,025.87, 2 open — ON 1.1137 sh @ $71.05 → $67.90, DXPE 0.4554 sh @ $163.59 → $159.20. Both above SL (ON 66.45 = 2.18% away, DXPE 152.34 = 4.50% away).",
        "",
        "---",
        "",
        "## ⚡ Pending decisions (FAST mode — alerts only, no new entries)",
        "",
        "**0 exit signals — the book is flat.** ZS 15 sh and AMZN 10 sh are phantom from an old brief; nothing to hold, trim, or trail.",
        "",
        "**Monitor verdicts vs latest 3-expert review (23 Dec 04:30):** the panel was 3/3 no-trade on all 27 names. Every label HOLDS. Two monitor labels are stale and carry no authority:",
        "",
        "- **AMZN** `🟢 UPTREND entry-on-dip $257.78–$252.35` — band is 1.84–2.53 ATR below spot and prices R1 0.96. No dip-buy.",
        "- **RDDT** `entry on dip $134.25–$124.77` — 9–17% ABOVE spot. Inverted.",
        "",
        "| Ticker | Spot | Expert gate | Distance | Why no action |",
        "|---|---|---|---|---|",
        "| **AMZN** | $271.47 | close > $273.00 on ≥1.2x | **0.56%** | Closest name on the board; vol 0.12x. R1 0.17 at the gate — needs a ≥52.3M cap-claim, not a drift. |",
        "| **RDDT** | $114.51 | close > $116.67 on ≥1.2x | **1.89%** | RSI 82.1 at the 20d high. Extended, not a breakout. |",
        "| **GDDY** | $104.79 | close > $106.85 on ≥1.2x, closeLoc ≥66.7% | **1.97%** | The only real decoupler (ρ_SPY 0.141). +3.48% on 0.04x — gate unclaimed. Only armed level on the board. |",
        "| **GOOG** | $284.39 | close > $292.66 on ≥1.5x | **2.91%** | 21 Dec upthrust at 292.66 still unclaimed. Kill < $282.56. |",
        "| **CRWV** | $53.00 | reclaim $55.84 on ≥1.1x | **5.36%** | −3.39% on 0.16x; failed SMA50 retest. R1 1.00 at spot. |",
        "| **FBK** | $43.95 | wick < $42.54 close > $43.21 on ≥0.9x | **3.21%** | 18 Dec 3.18x distribution bar still unclaimed. RSI 15.5 is a condition, not a signal. |",
        "| **NVDA** | $135.54 | close > $141.72 on ≥1.2x | **4.56%** | −4.17%, below SMA20. Semis cohort distributing. |",
        "",
        "**Armed, not triggered —** GDDY only: close > $106.85 on ≥1.2x AND closeLoc ≥66.7%. Kill < $101.00. At the gate: entry 106.85, stop 101.00, TP1 114.00, R1 1.22 (p_be 45%), 2 sh ($210, risk $16.80 of a $73.27 unit, 1.40 ATR).",
        "",
        "**Semis cohort still the whole story.** NVDU −8.74%, MRVL −8.60%, MKSI −8.55%, ACMR −9.08%, AMKR −7.99%, CRWV −3.39%, NVDA −4.17%, GFS −5.67%, ON −4.46%, ADI −3.87%, TXN −3.34%. One bet, not eleven (avg pairwise ρ 0.86). No long is viable in the cohort until volume returns with a close in the upper third.",
        "",
        "---",
        "",
        "*Intraday alert-only — no expert delegation, no orders. FULL 3-expert review next fires 04:00 local (04:30 ICT).*",
    ]


def build() -> None:
    rows = parse_snapshot(REPORT.read_text())
    lines = [
        "# 📡 Entry Monitor — Wed 23 Dec 2026 22:30 ICT (intraday)",
        "",
        *build_table(rows),
        "",
        *build_narrative(),
    ]
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT} rows={len(rows)}")


if __name__ == "__main__":
    build()
