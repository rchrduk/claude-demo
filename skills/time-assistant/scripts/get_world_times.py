#!/usr/bin/env python3
"""
Prints the current time in five fixed cities: Sydney, London, Boston, Tokyo, Munich.

Uses the system clock plus the IANA tz database (via zoneinfo, stdlib since Python 3.9)
so results are always correct for today's date, including daylight saving rules.
"""

from datetime import datetime
from zoneinfo import ZoneInfo

CITIES = [
    ("Sydney, Australia", "Australia/Sydney"),
    ("London, England", "Europe/London"),
    ("Boston, USA", "America/New_York"),
    ("Tokyo, Japan", "Asia/Tokyo"),
    ("Munich, Germany", "Europe/Berlin"),
]


def main():
    now_utc = datetime.now(ZoneInfo("UTC"))
    rows = []
    for label, tz_name in CITIES:
        local = now_utc.astimezone(ZoneInfo(tz_name))
        rows.append((label, local))

    width = max(len(label) for label, _ in rows)
    for label, local in rows:
        print(f"{label.ljust(width)}  {local.strftime('%A, %d %B %Y, %H:%M:%S %Z (%z)')}")


if __name__ == "__main__":
    main()
