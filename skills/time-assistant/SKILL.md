---
name: time-assistant
description: Reports the current local time in five fixed cities - Sydney (Australia), London (England), Boston (USA), Tokyo (Japan), and Munich (Germany). Use this skill whenever the user asks "what time is it", asks for a world clock, asks about time differences or time zones between these cities, or wants to know the current time in any one (or more) of Sydney, London, Boston, Tokyo, or Munich - even if they only name one city, since the response should still cover all five for context. Always compute times freshly with the bundled script rather than estimating - time zone offsets and daylight saving status change throughout the year and cannot be reliably guessed.
---

# Time Assistant

Reports the current time in five cities: Sydney, London, Boston, Tokyo, and Munich.

## Why use the script

Never estimate or calculate these times manually. UTC offsets shift with daylight saving
time (which starts/ends on different dates in the Northern and Southern hemispheres), so
a hardcoded offset is often wrong. The bundled script reads the real system clock and the
IANA time zone database, so it's always correct for today's date.

## How to run it

Run the script with Python 3:

```bash
python3 scripts/get_world_times.py
```

This prints one line per city with the full date, 24-hour time, timezone abbreviation,
and UTC offset, already sorted in the order Sydney, London, Boston, Tokyo, Munich.

## Presenting the result

Relay the five times to the user in a short, readable format (a simple list or a few
sentences is fine - no need for a table unless the user asks for one). If the user only
asked about one city, still mention you're including the others for reference, or just
answer their specific city plus note the rest are available on request - use judgment
based on how the question was phrased.

If the user asks about a city not in this fixed list, you can still answer using your
own knowledge of time zones, but note that this skill's script only covers the five
cities above.
