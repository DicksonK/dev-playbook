# Check who is asking before doing work for them

**Problem.** A handler does slow or shared work first (an address lookup, a
call to a paid API, sending a message, resizing an upload) and only then asks
the database to save, where the permission check lives. Anyone signed in,
even someone with no right to save, can make the server do that work again and
again: a bill, or an outside service blocking your server for abuse. It is easy
to miss because the save is still refused, so tests and the data look fine.

## Do

- Before any outside call or costly work, make one cheap read **through the
  caller's own session** that only permitted people can see. With row-level
  security, "can I see this space's row?" is enough.
- When editing an existing record, reading the record first does this for you.
  When creating one, there is nothing to read yet: check the parent (the
  project, the day, the folder) instead.
- Return the same answer whether the parent does not exist or the caller may
  not see it, so the check leaks nothing.
- Keep the real check in the database as well. The early one is about cost,
  not correctness.

## Avoid

- Trusting the final database refusal to cover everything before it.
- Rate limiting as the only fix: it slows the abuse but still pays for it.

## Check

- Unit test: a client that sees nothing, and a stubbed `fetch` that fails the
  test if called. The handler refuses and `fetch` was never called.
- Run that test against the old code first and watch it fail.
