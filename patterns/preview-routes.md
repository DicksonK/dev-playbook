# Preview routes: see every screen without signing in

**Problem.** Screens behind sign-in, with live data and the real clock, are slow
to look at and hard to test: "what does it show at 3 pm on day 2, mid-flight?"

## Do

- Add **development-only routes** (`/dev/preview`, `/dev/preview/status`…) that
  render the real page components with an **invented sample** dataset.
- Accept **`?now=`** (an ISO instant) and pass it as the page's clock, so any
  moment of the timeline can be shown.
- Gate them with an environment flag and **return 404 in production**.
- Seed the sample with every state worth seeing: done, skipped, picked, waiting
  to sync, options, bookings.

## Avoid

- Real data in the sample. Invent it.

## Check

- Screenshots from preview routes are part of every UI change (see the
  `look-before-shipping` skill).

The `now` in these routes is the same seam as in
[times and time zones](time-zones.md).
