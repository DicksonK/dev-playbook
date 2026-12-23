# Alternatives on a map, lettered to match the list

**What it is.** When one stop in a plan has alternatives (other cafés for
lunch, other walks), opening that stop shows them on the map as **dashed pins
lettered after the stop's number** (4A, 4B, 4C), with the same letters on the
alternatives' cards in the list. The map zooms to the stop and its
alternatives, then back to the whole day when the stop closes.

## How it works

- **One function makes the letters** for both the map and the list, so they can
  never disagree: alternatives in their saved order get A, B, C after the stop's
  pin number. A stop with no numbered pin gets plain letters.
- **Pins:** solid for the plan, dashed and pale for alternatives, always under
  the plan's pins. Pins keep fixed colours, because the map tiles stay light in
  dark mode.
- **Only while the stop is open,** so the day's map stays uncluttered.
- **Zoom to fit:** alternatives are usually close to the stop and hide under its
  pin at the day's zoom. Fit the map to the stop plus its alternatives (with a
  maximum zoom), and restore the day's bounds when the stop closes.
- **Mind what covers the map:** on a wide screen a detail card may sit over part
  of the map. Measure it and fit into the larger clear part (beside it or below
  it). Also make sure another "bring the stop into view" movement does not run
  after the zoom and cancel it.
- Only alternatives located precisely get a pin; one known only to its town gets
  none, since a pin would pretend to an exact spot.

## Check

- Phone and desktop: all lettered pins visible and not under the card; the list
  shows the same letters; closing the stop restores the full view.
