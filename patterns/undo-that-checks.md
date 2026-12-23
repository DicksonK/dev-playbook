# An undo that checks before it restores

**Problem.** Undo often means "write the old copy back". If the record was edited
in the meantime, on this device or another, that silently destroys the newer
edit. The longer Undo stays on screen, the likelier this is.

This is for undoing something already saved. For taking back an action before it
is sent, see [hold, then send](../design/hold-then-send.md).

## Do

- **Keep two copies:** the record just before the action and just after it.
- On Undo, in one transaction, **compare the current record with the "after"
  copy.** Same: write "before" back. Different: change nothing and say so ("This
  has changed since, so it was left as it is").
- **Compare only the fields people edit.** Sync times and values filled in by the
  system change by themselves and should not block an undo.
- For a **group action where the parts belong together** (a merge, a bulk
  confirm), undo all or nothing. Where they are independent (ten items marked
  done), undo the untouched ones and say how many were left.
- **Undo through the normal save path,** so it syncs like any other edit.
- **Put Undo where the thing was:** a line in place of the card that left. Use a
  short message only when the whole screen has changed.
- After an undo, briefly highlight the row that came back
  ([motion that explains](../design/motion-that-explains.md)).

```ts
async function undo(before: Item, after: Item) {
  return db.transaction("rw", db.items, db.outbox, async () => {
    const now = await db.items.get(before.id);
    if (!now || !EDITABLE.every((field) => now[field] === after[field])) return false;
    await saveItem(before); // the usual save, so it is queued for sync
    return true;
  });
}
```

(`===` suits plain values; compare lists and objects by content.)

## Avoid

- A list of editable fields nobody updates. Type it against the record, and
  revisit it whenever a field is added.
- Undo lines that outlive sign-out: they can name private records.

## Check

- Act, edit the record, then Undo: the edit survives and the message says why.
- Act, let a background job fill in a value, then Undo: it works.
