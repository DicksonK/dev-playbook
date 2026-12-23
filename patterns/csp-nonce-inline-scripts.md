# Strict CSP with a few inline scripts

**Problem.** A strict Content-Security-Policy blocks inline scripts. But a few
jobs must run before the page's bundles load: applying a saved colour theme
before first paint, or scrolling a list to "now" on a slow device.

## Do

- Set a **per-request nonce** in the request middleware / proxy
  (`script-src 'self' 'nonce-…' 'strict-dynamic'`) and pass it to the render in
  a request header.
- Read it where you render the inline script and put it on the tag:
  `<script nonce={nonce} dangerouslySetInnerHTML={{ __html: CODE }} />`.
- Keep inline code **tiny, old-style JavaScript** (no modules, wrapped in
  `try`), and keep it as a string constant next to the code it mirrors, so the
  two can be tested together.
- For a script that changes `<html>` attributes before hydration, add
  `suppressHydrationWarning` to `<html>`.
- Keep a normal client-side effect doing the same job afterwards (for changes
  after first paint, such as a refresh).

## Avoid

- `'unsafe-inline'`.
- Rendering pages statically when they carry a nonce: each response needs its
  own.

## Check

- Load the page with the app's script bundles blocked (in Playwright,
  `page.route("**/_next/static/chunks/**", r => r.abort())`): the inline job
  still happens, and the console shows no CSP errors.
