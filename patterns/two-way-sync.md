# Two-way sync for records people edit

**Problem.** Several devices keep a full copy of the same records and edit them
offline. A queue of actions (see
[offline-first actions](offline-first-queue.md)) covers sending; this covers
bringing changes back and settling clashes, for a small group that rarely edits
the same record at once.

## Shape

- Each device has the tables, an **outbox** of row ids waiting to be sent, and a
  **cursor per table** (the newest server time it has seen).
- Save the row and its outbox item **in one local transaction**.
- One sync: **pull, then push**. Pushing first would overwrite a newer edit made
  elsewhere before you had seen it.

## Do

- **Create ids on the device**, and send with an upsert, so a retry is harmless.
- **Let the server stamp `updated_at`** in a trigger, never the device.
- **Reach the cursor back a few minutes on every pull.** In Postgres `now()` is
  when the transaction started, so a slow one can land behind your cursor.
  Applying a row twice does no harm.
- **Page by (`updated_at`, `id`)**, not by offset or time alone: a bulk write
  gives many rows the same time. Stop on an empty page, not a short one, since
  the server may cap the page size.
- **Nothing waiting for a row? Take the server's copy,** whatever the clocks
  say. Compare times only when a local edit is waiting, and tell the person when
  their edit was replaced
  ([where to show it](../design/pull-to-show-status.md)).
- **Do not let one bad row block the rest.** When a batch is refused, send its
  rows one by one, keep the failures with their reasons, and carry on.
- **Clear only the outbox items you read at the start of the push,** so an edit
  made during it goes next time.
- **Send parents before children,** so foreign keys hold.
- **Delete by marking** (`deleted_at`), so other devices hear about it.
- **Run one sync at a time.** A request during a run queues one more.
- Sync on start, on reconnecting, on returning to the screen and shortly after a
  save, and retry with growing waits.

## Know the limit

This is last-write-wins on whole rows. An edit that reaches the server between
your pull and your push can still be overwritten. That is a fair trade for a
handful of people; for many editors, check a version on the server or merge by
field.

**A wrong phone clock can pick the wrong winner.** The server's copy carries the
server's time, but a waiting edit carries only the device's. A phone set fast
wins clashes it should lose, and a slow one loses clashes it should win. Checking
a version on the server avoids this, because no clock is compared.

For actions rather than records (a check-in, "done"), use
[the queue's rule](offline-first-queue.md): the one that happened later wins. It
has the same weakness.

## Check

- Unit-test the engine with an in-memory remote: a clash each way, a refused
  row, a save during a push, and a large batch that shares one timestamp.
- Two browsers: edit different records offline in both, reconnect, compare.
