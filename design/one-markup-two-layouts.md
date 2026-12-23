# One markup, two layouts: cards on a phone, one band on a computer

**What it is.** The same HTML shows as stacked cards on a phone and as a single
horizontal band on a wide screen, with no JavaScript and no duplicate markup.

On a phone, a summary page reads top to bottom: a card with the latest news and
what is next, then a card with the clocks. On a computer that wastes the width,
so the same three parts sit side by side in one bordered band.

## How it works

```html
<section class="band">
  <div class="card news">
    <div class="latest">…</div>
    <div class="next">…</div>
  </div>
  <div class="card clocks">…</div>
</section>
```

```css
@media (min-width: 64rem) {
  .band { display: grid; grid-template-columns: 1.3fr 1.1fr auto;
          /* the band takes the card look */ border: 2px solid; padding: 1.2rem; }
  .band > .card { border: 0; box-shadow: none; padding: 0; margin: 0; }
  .news { display: contents; }          /* its two children join the band's grid */
  .next, .clocks { border-left: 1px solid var(--line); padding-left: 1.6rem; }
}
```

`display: contents` lets the inner card's children become direct grid items on
wide screens, while on phones they stay inside their card.

## In an app with a side column

The same idea scales to a whole app screen: on a phone the parts stack in
reading order; from a tablet width the plan runs down one side and a map or
detail fills the other. Keep the phone's order as the source order and let
CSS place the parts. Move only what must stay in view (the open item, the main
action) into the side column, and do that in code with `matchMedia` after the
page loads, so the first paint on a phone is unchanged.

## Where it helps

- Pages that must stay light (no client code), such as a read-only page for a
  wide audience.
- Any summary that reads as a stack on a phone and a row on a computer.

## Check

- Phone and desktop screenshots of the same page; the page is no wider than the
  screen at either size; reading order is the same for screen readers.
