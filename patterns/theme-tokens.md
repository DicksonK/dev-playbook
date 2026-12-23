# Colour themes and dark mode with tokens

**Problem.** People want a different look, a dark mode that follows the device or
not, and high contrast in bright sun. Hard-coded colours make each of these a
rewrite.

## Do

- Use **CSS custom properties** for every colour (`--paper`, `--card`, `--ink`,
  `--muted`, `--sign`, `--press`, `--done`, `--now`…), named for their job, not
  their hue.
- The default theme lives on `:root`; each other theme is
  `:root[data-theme="x"]` with **the full token set**, for light and dark.
- Dark mode follows the device unless overridden:
  `@media (prefers-color-scheme: dark) { :root:not([data-mode="light"]) {…} }`
  plus `:root[data-mode="dark"] {…}`, and set `color-scheme` to match.
- Save the choice **on the device** (localStorage) and apply it **before first
  paint** with a tiny inline script (see the CSP pattern), so the page never
  flashes the default.
- Anything that reads dark mode in code (a map style) asks one helper that
  checks the override first, then the media query.
- Keep colours **fixed where the background is fixed**, such as pins on a light
  map tile.
- Include a **high-contrast theme**: black, white and a strong accent.

## Avoid

- Text colour from a token on a background that does not change with the theme
  (a yellow that stays light in dark mode needs a fixed dark text colour).

## Check

- A test that every theme in the list has light and dark blocks in the
  stylesheet.
- Screenshots of a few key screens in each theme, light and dark.
