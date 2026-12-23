# Times and time zones

**Problem.** Plans cross time zones and the date line. People at home read times
in their own zone. Mixed-up times cause missed flights and worried families.

## Do

- **Store instants in UTC plus an IANA zone per item** (`Europe/Lisbon`), and
  an end zone when it differs (a flight).
- **Show local time first, home time second:** "9:00 am WET (6:00 pm JST)".
  Always write the zone abbreviation.
- A day belongs to **the place's date**, not the server's. Work out "today" from
  where the group is.
- Expect **missing and doubled dates.** Crossing the date line westwards (Los
  Angeles to Tokyo) can skip a calendar day entirely; eastwards, a date can
  happen twice. Say so in words ("there is no Saturday for them").
- Put the clock behind a seam: every page takes `now`, and a preview or test can
  pass any instant (`?now=2030-05-10T14:00:00Z`).

## Avoid

- `new Date("2027-03-02")` for a calendar date: it is midnight UTC, which is the
  day before in half the world. Keep calendar dates as `YYYY-MM-DD` strings.
- Formatting with the device's zone by accident. Pass the zone every time.

## Check

- Tests with fixed instants on both sides of a zone change and across the date
  line.
