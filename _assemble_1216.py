#!/usr/bin/env python3
"""Assemble the 16 Dec 2026 daily_entry_report.md from the three authored parts."""
from pathlib import Path

BASE = Path("/root/.hermes/profiles/trader/scripts")
head = (BASE / "_report_1216.py").read_text().split(chr(34)*3, 2)[1]
body = head + (BASE / "_part2.txt").read_text() + (BASE / "_part3b.txt").read_text()
(BASE / "daily_entry_report.md").write_text(body)
print("OK", len(body), "bytes")
