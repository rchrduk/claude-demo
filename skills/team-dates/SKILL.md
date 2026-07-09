---
name: team-dates
description: Checks upcoming birthdays and work anniversaries for colleagues listed in data/colleagues.json and flags anything falling within the next 14 days. Use this skill whenever the user asks about upcoming birthdays, work anniversaries, "who has a birthday coming up", "any anniversaries this month", or wants a heads-up on team dates. Always run the bundled script rather than reading the JSON and computing dates by hand - date math (leap years, year rollover) is easy to get wrong.
---

# Team Dates

Checks a list of colleagues for birthdays and work anniversaries landing in the next 14 days.

## Why use the script

Comparing dates by hand is error-prone, especially near year-end (a birthday on
January 3rd is "upcoming" in late December) and around leap years (February 29th).
The bundled script normalizes each date to the current year, handles the year-rollover
case, and sorts results by how soon they occur, so you don't have to reason about any
of that manually.

## Data file

Colleague data lives in `data/colleagues.json`. Each entry has:

```json
{
  "name": "Full Name",
  "birthday": "MM-DD",
  "work_anniversary": "MM-DD"
}
```

The bundled file ships with placeholder entries - remind the user to fill in real
colleague names and dates before relying on the output. If the user gives you dates,
edit `data/colleagues.json` directly rather than asking them to do it by hand.

## How to run it

Run the script with Python 3:

```bash
python3 scripts/check_dates.py
```

This prints every birthday or work anniversary that falls within the next 14 days
(inclusive of today), sorted soonest-first, with the colleague's name, the event type,
and how many days away it is. If nothing is coming up, it says so.

## Presenting the result

Relay the results as a short list (name, event, days away). If the list is empty, just
tell the user nothing is coming up in the next two weeks - no need to pad the response.
