# A route line where "now" is always in view

**What it is.** A journey shown as a horizontal line of stops: filled behind,
highlighted where you are, pale ahead. Long journeys scroll sideways, and the
line opens with **the current stop second**, so "where are they now?" is
answered at a glance, with the previous stop for context.

```
  Lisbon        Porto                       ← names above and below in turn
 ●━━━━━━━━●━━━━━━━━◉─────────○─────────○
       Coimbra     Braga (now)   Vigo
```

## How it works

- **One stop per stay.** Fold consecutive repeats of the same place, and compare
  names without the region suffix ("Springfield" and "Springfield, OR" are one
  stop). A place visited again later appears again.
- **Names alternate above and below the line** (`:nth-child(even)` moves the
  label to the bottom row of a three-row grid), so each name gets twice the
  width of its stop without overlapping.
- **The line itself** is each stop's `::before`, coloured by state: done, the
  current stop half done half pale (a gradient at 50%), ahead pale. The first
  and last stops draw only their inner half, and their names align to the
  edges instead of centring past them.
- **Scrolls when long:** `overflow-x: auto` on a box that reaches the card's
  edges, with a **fade over the card's padding** (`mask-image` gradient) so a
  cut-off name reads as "more this way".
- **Opens on "now", second:** scroll so the stop before "now" sits at the start.
  Do it twice: a few lines of inline script right after the line (runs before
  the page's bundles load, important on slow devices; needs the CSP nonce), and
  an effect that repeats it when "now" moves after a refresh.
- **Says it in words too:** a screen-reader-only "(where they are now)" and
  "(behind them)" on each name.

## Check

- A short journey fits with no scroll. A long one opens with the current stop
  second, with scripts blocked as well as with them.

See also [alternatives on a map](options-on-map.md) and
[times and time zones](../patterns/time-zones.md).
