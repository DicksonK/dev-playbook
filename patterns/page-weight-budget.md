# A page-weight budget for slow devices

**Problem.** Some readers have old tablets on slow connections. A page that is
light today gets heavy one small change at a time.

## Do

- Set a **number** (for example 200 KB gzipped: HTML plus every script and
  stylesheet the page loads) and write down each measurement with what changed.
- **Measure the production build**, not dev: build, start, fetch the page,
  gzip it and every asset it references, and add them up. A short script makes
  this one command.
- Keep that page **server-rendered with no extra client libraries.** Do the
  layout in CSS (one markup, different stylesheets for phone and desktop).
- Use the **device's own fonts** on that page.
- When a shared stylesheet grows for other pages, re-measure this one.

## Avoid

- Pulling a map, chart or date library into a page "just for one thing".

## Check

- The measurement is run before shipping any change that touches the page or
  the shared stylesheet, and recorded.
