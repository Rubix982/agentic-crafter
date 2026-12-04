# R-075 · Storing times and zones, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

W3C, "Working with Time and Time Zones" (Working Group Note)
- TZ1 Distinguishes incremental time (an instant, counted from an epoch, such as UTC) from field-based time (year, month, day, hour as people use them), and "floating" times not tied to any zone (an alarm at 7:00 wherever you are).
- TZ2 A UTC offset is not a time zone; zones are identified by IANA tz database IDs such as America/Los_Angeles, because offsets change with daylight saving and with government decisions.
- TZ3 The tz database is updated several times a year as governments change rules.

Jon Skeet, "Storing UTC is not a silver bullet" (2019)
- SK1 For a future event entered in local time (a conference at 9:00 in Amsterdam next year), store the local date and time plus the zone ID, not a UTC instant, because the zone's rules may change before the event (his example: a country changing its daylight-saving rules).
- SK2 Converting to UTC at save time bakes in the rules known on that day; if the rules change, the stored UTC value now maps to the wrong local time.
- SK3 Past events (timestamps of things that happened) can safely be stored as UTC instants.
