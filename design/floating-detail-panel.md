# A detail panel that floats over a full-width table

**What it is.** On a tablet or computer, picking a row slides its details in from
the right, over the table. The table keeps its full width and its place. On a
phone the same details are a screen of their own.

A fixed side-by-side layout squeezes the table all the time, even with nothing
picked, and leaves too little room on a tablet.

## How it works

- **Position:** fixed, about 12px in from the top, right and bottom, around 400px
  wide, with rounded corners, a hairline edge and a soft shadow, so it reads as
  lying on top.
- **It scrolls by itself,** with `overscroll-behavior: contain`.
- **A bar at the top:** close, "4 of 28", previous and next. People can read
  through a list without going back to it.
- **The picked row stays highlighted,** also after closing, so the place is kept.
- **It leaves faster than it arrives** (about 200ms against 320ms). Keep the last
  record in the panel while it slides away, or it empties mid-movement.
- **When closed** it is `inert` and `visibility: hidden`, so Tab never lands in
  it. Delay the hiding until the slide has finished.
- **Reduced motion:** a short fade instead of the slide.

## Keys

| Key | Does |
|---|---|
| ↑ ↓ | Move to the next row; an open panel follows |
| Enter | Open the highlighted row |
| Esc | Close |
| E | Edit |
| / | Search |

- Ignore them while someone is typing, and when Ctrl, Cmd or Alt is held.
- Let a focused button or link keep its own Enter.
- Turn them off when the table is replaced by another view, such as a calendar.
- Show them in one small line under the table.

## Avoid

- Dimming the page. The table is still in use, so this is not a dialog.
- Hiding the only copy of a column under the panel: repeat it in the details.

## Check

- Tablet and desktop widths: the panel fits, and the last row can be reached.
- Keyboard only: open, step, close, carry on from the same row.

For a summary page rather than a table, see
[one markup, two layouts](one-markup-two-layouts.md).
