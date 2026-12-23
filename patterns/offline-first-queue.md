# Offline-first actions that are never lost

**Problem.** People act where there is no signal: on a road, in a lift, abroad.
A tap that fails silently, or a spinner that never ends, teaches them not to
trust the app.

## Do

- **Save on the device first, send second.** Write each action to IndexedDB
  with an id made on the device, then try to send it. It leaves the queue only
  when the server confirms it.
- **Make sending idempotent.** The server ignores a repeat of the same id, so a
  retry after a lost reply changes nothing.
- **Record two times:** when it happened (on the device) and when the server got
  it. Show both where it matters ("recorded 9:04, sent 9:40").
- **Show the result at once.** Apply queued actions to what the page shows, with
  a pure function that follows the same rules as the server (a "twin" of the
  server function, tested against the same cases).
- **Resolve conflicts by when it happened, not when it arrived.** The later
  action wins; an older one arriving late changes nothing. This suits actions
  (a check-in, "done"). For whole records people edit, use
  [two-way sync](two-way-sync.md).
- **Know that "when it happened" is the device's clock.** A phone set an hour
  fast wins clashes it should lose. Keep the server's time beside it, so a wrong
  clock can be spotted.
- **Say plainly what is waiting:** "saved on this phone, not sent yet", and a
  count of what is still queued.
- **Give a short undo.** Hold an everyday action a few seconds before sending, so
  a slip of the thumb can be taken back. See
  [hold, then send](../design/hold-then-send.md).
- **Keep a half-typed form too.** Phones close apps in the background. Save the
  draft on the device as it is typed, and offer it back for some hours ("Picked
  up where you left off", with "Start again"). Clear it on save and on sign-out,
  and fill in fields an older version of the draft lacks.
- **Never wipe unsent work because a session ended.** If the person taps Sign
  out, say how many changes would be lost, then clear the device. If the session
  ends by itself (revoked, expired), clear only when nothing is waiting;
  otherwise keep the queue and send it after they sign in again.

## Avoid

- Reading every failed session check as "signed out". Offline, a timeout, a 408,
  a 429 or a 5xx is a connection problem.
- Optimistic UI with no queue behind it: it looks sent and is gone on reload.
- A queue that keeps retrying a request the server refused: tell the person
  once, why, and drop it.
- Comparing timestamps as strings: `+00:00` and `Z` are the same instant.
  Compare parsed times.

## Check

- Unit-test the queue with an injected store and sender (no browser needed).
- In the browser: go offline, act, reload, come back online, confirm it arrives
  once.
- Revoke the session on the server with a change still waiting: after signing in
  again, the change arrives.

For records edited on several devices, see [two-way sync](two-way-sync.md).
