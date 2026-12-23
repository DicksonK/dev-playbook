---
name: look-before-shipping
description: Use after changing anything a user sees, before saying it is done. Screenshot the changed screens at phone and desktop widths, in light and dark, read them, and fix what is wrong.
---

# Look before shipping

1. **Start the app** with a way to reach the screen without signing in (a
   preview route with invented data and a fixed clock, if the project has one).
2. **Script the browser** (Playwright works well) to open each changed screen at
   390×844 and at about 1280×900, with `colorScheme: "light"` and `"dark"`, and
   to tap into the states that matter (a card opened, a tab switched).
   When the layout changes with the screen, add the sizes where it breaks: a
   small phone (375×667, and 320 wide), a phone on its side (844×390), a
   tablet upright (820×1180) and a big screen (1440 wide).
3. **Measure as well as look:** check that the page is no wider than the screen,
   that scrolling boxes start where intended, and that the console has no
   errors. With fixed bars, compare `getBoundingClientRect()` of the last
   button and the bar: a few pixels of overlap is easy to miss by eye. For
   anything that changes on scroll, scroll slowly back and forth across the
   point where it changes and watch for flicker.
4. **Read every screenshot.** Look for text running into other text, words cut at
   edges, bad line breaks, empty gaps, tiny or faint text, things hidden under
   other things, and colours that fail in dark mode.
5. **Fix, then shoot again.** Repeat until clean.
6. For behaviour that must work before scripts load, **block the bundles** and
   check again.
7. **Stop the servers you started.**

Say in your reply what you looked at and what you fixed. Do not claim you
checked something you did not.
