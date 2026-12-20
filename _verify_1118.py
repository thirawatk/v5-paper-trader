"""Confirm the monitor's POSITIONS literal now holds AMZN only, and print the alert header."""
import ast
import json
from pathlib import Path

SCRIPTS = Path("/root/.hermes/profiles/trader/scripts")


def read_positions(path):
    tree = ast.parse(path.read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "POSITIONS" for t in node.targets):
            return ast.literal_eval(node.value)
    raise RuntimeError("POSITIONS not found")


def main():
    positions = read_positions(SCRIPTS / "monitor_entries.py")
    print("POSITIONS:", positions)
    journal = json.loads((SCRIPTS / "trade_journal.json").read_text())
    print("realized:", journal["realized_summary"]["closed_trades"], "trades,", journal["realized_summary"]["total_pnl_usd"])
    print("cash_available:", journal["cash_available"]["amount"])
    alert_head = (SCRIPTS / "entry_monitor_alert.md").read_text().splitlines()[:2]
    print("alert first lines:", alert_head)
    rows = [line for line in (SCRIPTS / "entry_monitor_alert.md").read_text().splitlines() if line.startswith("| **") or line.startswith("| **")]
    print("summary table rows:", len([line for line in (SCRIPTS / "entry_monitor_alert.md").read_text().splitlines() if line.startswith("|")]) - 2)


if __name__ == "__main__":
    main()
