# Don't ship a feature that promises more than it does

**Problem.** A feature can look like a safety net without being one: an "I need
help" button that alerts nobody, a "synced" label on data that only lives on
the device. People rely on what a feature seems to promise.

## Do

- For each feature, write down **what actually happens** when it is used, and
  who finds out and when.
- If the honest answer is weaker than the label suggests, **either build the
  missing part or take the feature out**, and point people to what does work
  ("call emergency services").
- For anything that worries an audience (alarms, red banners, "last seen 2 days
  ago"), ask whether it helps them act, or only worries them.

## Check

- A short review before shipping: "If someone relied on this in a bad moment,
  would it do what they expect?"
