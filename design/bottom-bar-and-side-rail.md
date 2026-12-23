# One bar for getting around: along the bottom on a phone, down the side on a bigger screen

**What it is.** One set of places to go (say Home, Today, Everything, More),
always in the same place on every view: a bar along the bottom of a phone, a
rail down the left of a tablet or computer. It replaced buttons that sat at
the top of some views and the bottom of others, which people noticed at once:
the way around should never move.

## How it works

- **Four buttons, an icon and a word each.** The current one is marked
  (`aria-current="page"`) with a filled shape behind it, not only a colour.
  The last one, **More**, opens a small sheet for the rarer places (account,
  settings, who can see what). In the sheet: focus moves to the first link,
  Escape and a tap on the backdrop close it.
- **A fixed bar plus a spacer.** The bar is `position: fixed`; an empty block
  the bar's height sits at the end of the page so the last content can scroll
  clear of it. Pad both with `env(safe-area-inset-bottom)` for phones with a
  home indicator.
- **Hide the bottom bar while typing.** On a phone the on-screen keyboard
  pushes fixed bars up over the field. Listen for `focusin`/`focusout` on the
  document and set `hidden` on the bar while an input, textarea or select has
  focus.
- **The rail switches on by width and height together:**

  ```css
  @media (min-width: 48rem) and (min-height: 32rem) { /* rail down the left */ }
  ```

  A phone on its side is wide but short. Width alone would give it a rail and
  waste its little height. With both, it keeps the bottom bar.
- **The rail stays while typing:** a keyboard never covers the side, so
  override the hidden state inside the media query.
- **A main action stays above the bar.** If one view has a primary button
  that must stay in reach (send, check in, pay), make its group
  `position: sticky` with `bottom` set to the bar's height plus the safe-area
  inset, and a solid background. Without that, on a page taller than the
  screen, the button scrolls under the bar.
- **Every view centred at the same width** on a big screen. If one view is
  wider or left-aligned, the page jumps sideways when switching views.

## Check

- The last button on each view ends above the bar's top edge
  (`getBoundingClientRect`) at 375×667 and 390×844, not only by eye.
- A phone on its side (844×390) shows the bottom bar; a tablet (820×1180)
  shows the rail.
- Focusing a text field on a phone hides the bar, and leaving it brings the bar
  back.
- Switching between views on a 1440px screen: nothing moves sideways.

See also [One markup, two layouts](one-markup-two-layouts.md).
