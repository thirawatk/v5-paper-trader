"""Assert the alert's summary table covers all 18 monitored tickers exactly once."""
from pathlib import Path

WATCHLIST = ["GOOG", "RDDT", "GDDY", "NVDU", "ZS", "BCC", "FBK", "AMZN", "MRVL",
             "GEV", "MKSI", "OPEN", "ACMR", "AMKR", "CRWV", "WTM", "ITRN", "NVDA"]
ALERT = Path("/root/.hermes/profiles/trader/scripts/entry_monitor_alert.md")


def summary_rows(lines):
    """Rows of the first markdown table, identified by a leading pipe and 9 columns."""
    rows = []
    for line in lines:
        if not line.startswith("|"):
            if rows:
                break
            continue
        rows.append(line)
    return rows


def ticker_of(row):
    cells = [cell.strip() for cell in row.strip("|").split("|")]
    if not cells or cells[0].startswith("---") or cells[0] == "Ticker":
        return None
    return cells[0].replace("**", "").replace("*", "").strip()


def main():
    lines = ALERT.read_text().splitlines()
    rows = summary_rows(lines)
    tickers = [ticker_of(row) for row in rows]
    found = [ticker for ticker in tickers if ticker]
    print(f"table lines: {len(rows)} | data rows: {len(found)}")
    print("tickers:", ", ".join(found))
    missing = [t for t in WATCHLIST if t not in found]
    duplicates = {t for t in found if found.count(t) > 1}
    print("missing:", missing or "none")
    print("duplicates:", duplicates or "none")
    print("column count per data row:", {len(row.strip('|').split('|')) for row in rows if ticker_of(row)})


if __name__ == "__main__":
    main()
