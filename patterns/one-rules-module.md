# One rules module, many callers

**Problem.** The same change can be made from several places: the app's form,
an admin script, an AI assistant's tool, an import. Each grows its own copy of
the rules, and they drift.

## Do

- Put every rule for a kind of change in **one module** of plain functions:
  `saveItem`, `removeItem`, `pickOption`, … Validate input there (a schema), do
  the follow-on work there (recompute derived data, look things up).
- Have **every caller go through it**: the API route behind the UI, the CLI
  script, the assistant's tool server. Callers only parse input and present
  results.
- Let the **database have the final say** on who may do what (row-level
  security, or a security-definer function that checks the caller). The module
  turns its refusals into plain messages.
- Return a result object (`{ ok: true }` or `{ ok: false, status, error }`)
  instead of throwing, so every caller can show the reason.

## Avoid

- Business rules in React components or route handlers.
- An "admin" path that skips the checks because it is trusted.

## Check

- Tests call the module directly with an in-memory or local database.
- A grep for direct writes to the tables (outside the module and migrations)
  finds none.
