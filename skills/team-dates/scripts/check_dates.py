#!/usr/bin/env python3
"""
Reads data/colleagues.json and prints any birthday or work anniversary that
falls within the next 14 days (inclusive of today), sorted soonest-first.

Dates are stored as "MM-DD" (no year, since these events recur annually).
Entries with the literal placeholder "MM-DD" are skipped.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Optional

LOOKAHEAD_DAYS = 14
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "colleagues.json"


def next_occurrence(month_day: str, today: date) -> Optional[date]:
    try:
        month, day = (int(part) for part in month_day.split("-"))
    except (ValueError, AttributeError):
        return None

    for year in (today.year, today.year + 1):
        try:
            candidate = date(year, month, day)
        except ValueError:
            continue
        if candidate >= today:
            return candidate
    return None


def main():
    today = date.today()
    colleagues = json.loads(DATA_FILE.read_text())

    upcoming = []
    for person in colleagues:
        name = person.get("name", "Unknown")
        for field, label in (("birthday", "birthday"), ("work_anniversary", "work anniversary")):
            occurrence = next_occurrence(person.get(field, ""), today)
            if occurrence is None:
                continue
            days_away = (occurrence - today).days
            if days_away <= LOOKAHEAD_DAYS:
                upcoming.append((days_away, name, label, occurrence))

    upcoming.sort(key=lambda row: row[0])

    if not upcoming:
        print(f"No birthdays or work anniversaries in the next {LOOKAHEAD_DAYS} days.")
        return

    for days_away, name, label, occurrence in upcoming:
        when = "today" if days_away == 0 else f"in {days_away} day{'s' if days_away != 1 else ''}"
        print(f"{name} - {label} on {occurrence.strftime('%A, %d %B')} ({when})")


if __name__ == "__main__":
    main()
