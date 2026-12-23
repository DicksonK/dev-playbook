# Let a phone automation post to your app, safely

**Problem.** A phone shortcut, a sensor or a small script should add records
without anyone signing in. It cannot hold a session, it may run with no signal,
and it may send the same thing twice.

## Do

- **One random key per device** (32 random bytes). Show it once and store only
  its SHA-256 hash, with the owner and a label. A slow password hash is not
  needed for a key this random.
- **Give the key one power:** calling one narrow function that adds one pending
  record (see [capture, then review](capture-then-review.md)). It cannot read
  anything. In Postgres, a `security definer` function with a fixed
  `search_path`, and `execute` granted only to the roles that need it, is
  enough; no extra server.
- **Make repeats harmless.** The device stamps each event when it first sees it,
  and a unique constraint on (key, event time) ignores the second copy. Use an
  event id instead if two events can share a time.
- **Store parsed fields, never the raw message.** Strip what you must not keep
  before saving, and send no more than you need.
- **Set limits from the first version:** field length, a sensible range for
  values, and new records per key per hour.
- **Answer with a small fixed set of words,** so the device knows what to do:
  `added`, `repeat`, `unreadable`, `too long`. Anything else means "try later".
- **Keep a backup on the device.** Write the event to a file first, then send.
  Remove a line only when its answer was one of the settled words. The next
  event that gets through sends the older ones too.
- **Let the owner turn a key off** in the app. Off is final: make a new key.
- **If a script builds the device's setup file, the key is inside it.** Write
  it outside the repository, readable by the owner only (folder `700`, files
  `600`), and ignore its extension in git anyway.

## Avoid

- An admin or service key on the device.
- Different errors for "unknown key" and "turned-off key".
- Emptying the backup file after a send without reading the answers: a paused
  server or a rate limit then loses events.
- Choosing when two matches tie. Record "not known" and ask in review.

## Check

- Tests against the real migrations: a good event adds one record, the same
  event twice adds one, a wrong and a retired key get the same refusal, and the
  key's hash cannot be read back.
- `git check-ignore -v sample.<ext>` names the rule that keeps setup files out.
- Turn on flight mode, trigger two events, turn it off, trigger a third: three
  records arrive, once each.
