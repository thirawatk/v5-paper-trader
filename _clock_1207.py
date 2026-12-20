#!/usr/bin/env python3
"""Confirm Monday's US session has not started yet (04:30 ICT = Sunday 16:30 ET)."""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

now_utc = datetime.now(timezone.utc)
new_york = now_utc.astimezone(ZoneInfo("America/New_York"))
bangkok = now_utc.astimezone(ZoneInfo("Asia/Bangkok"))

print(f"UTC      : {now_utc:%Y-%m-%d %H:%M:%S %a}")
print(f"New York : {new_york:%Y-%m-%d %H:%M:%S %a %Z}")
print(f"Bangkok  : {bangkok:%Y-%m-%d %H:%M:%S %a %Z}")
print(f"US session open? weekday={new_york.weekday()} (0=Mon) and 09:30<=time<16:00 -> "
      f"{new_york.weekday() < 5 and (9, 30) <= (new_york.hour, new_york.minute) < (16, 0)}")
print("Most recent completed US session = last Friday 2026-12-04 (markets closed Sat/Sun).")
