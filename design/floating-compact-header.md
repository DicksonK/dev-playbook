# Don't shrink a sticky header: float a compact one over it

**What it is.** A page with a tall heading (a title, a row of chips to switch
between pages) needs to keep saying where you are once you scroll down. The
obvious build, a sticky heading that shrinks once scrolled, makes the page
flicker. What works: let the full heading scroll away as usual and, once it is
out of sight, slide a compact copy down over the top of the screen.

## Why shrinking fails

Shrinking the heading changes the page's height. The browser's scroll
anchoring then moves the scroll position to keep the content in place, which
can put the heading back in view, which makes it big again, which changes the
height again. Scrolling up slowly near the threshold, it flips between big and
small. Debouncing and hysteresis hide it; they do not cure it.

## How it works

- Watch the full heading with an `IntersectionObserver`. It is "gone" when it
  no longer intersects **and** its top is above the screen (so it does not
  count as gone below the screen):

  ```js
  new IntersectionObserver(([e]) =>
    setStuck(!e.isIntersecting && e.boundingClientRect.top < 0));
  ```

- The compact strip is `position: fixed; top: 0`, always in the page, moved
  out of sight with `transform: translateY(-110%)` and `visibility: hidden`.
  Showing it removes both. Animate the transform only under
  `prefers-reduced-motion: no-preference`, and delay `visibility` until the
  slide out has finished.
- While hidden, give it `aria-hidden="true"` and `inert`, so screen readers and
  the keyboard meet only one heading.
- Pad the strip with `env(safe-area-inset-top)`, and on wide screens offset it
  past any side rail.
- Keep the strip short: small chips and the title on one line.

## Check

- Scroll slowly up and down across the point where the heading leaves: no
  flicker, and the page height never changes (`document.body.scrollHeight`
  stays the same).
- With a screen reader or Tab, the strip is skipped until it shows.
