# Two audiences, one database: enforce it in the database

**Problem.** One app serves a trusted group (who see everything) and a wider,
lower-trust audience (who see a summary). Hiding fields in the UI is not
enough: the API will happily return them.

## Do

- Turn on **row-level security on every table**. Grant the wider audience
  nothing on the base tables.
- Give them a **view that lists its columns one by one** (never `select *`), so
  a column added later cannot leak. Coarsen there: a town instead of an address,
  a label instead of a name.
- Keep the **most sensitive fields in a separate table** with no policy for the
  wider audience at all. Better still, don't store them: link to where they
  live.
- Change data through **security-definer functions** that check membership and
  role first, with explicit `revoke` / `grant` on each function.
- For every new table, column or function, add a **test that the low-trust role
  cannot read or write it**, run against the real migrations (an embedded
  Postgres such as PGlite works well in CI).

## Avoid

- Relying on the client to filter.
- A view or function with default grants: many platforms grant execute to
  every role unless revoked.

## Check

- The access test suite runs on every change to migrations, and fails if a
  low-trust role can see a sensitive column through any route.
