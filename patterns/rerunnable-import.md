# An import you can run again

**Problem.** Moving years of history out of a spreadsheet is never right first
time. A one-shot script leaves duplicates on the second run, or wipes the fixes
people made in the new app since the first.

## Do

- **Derive each id from the source** (file, sheet and row, hashed into a UUID).
  The same row always gets the same id. This relies on rows keeping their place,
  so import from a frozen copy.
- **Insert only what is missing:** `on conflict (id) do nothing`. Rows edited,
  renamed or marked deleted in the app stay as they are.
- **Make dry run the default.** Writing needs an explicit `--apply`, and prints
  what it added and what was already there.
- **Prove it before writing.** Work out totals per year and category from the
  mapped rows, using **the app's own functions**, and compare them with the
  totals the source already shows. Any mismatch stops the run.
- **Compare with independent figures:** totals the spreadsheet saved, not ones
  your script worked out from the same rows.
- **List deliberate differences** by name in the report, so they are not lost
  among the failures.
- **Give gaps an honest home:** a hidden "not recorded" item, not a guess.
- **Write in batches** and say how far it got when one fails. A re-run finishes
  the job.
- **Keep private data out of the output:** check names, keys such as "2031 Travel"
  and counts, never rows. Database error details can echo values, so print only
  the error code.

## Avoid

- An upsert that overwrites. It undoes people's corrections on every run.
- Real rows as test data. Invent a small workbook.

## Check

- Run it twice: the second run adds nothing.
- Edit one imported record and delete another in the app, then run again: both
  stay as you left them.

To compare against a list with no shared ids, see
[match two lists](matching-two-lists.md). For converted amounts, see
[estimates and actuals](estimates-and-actuals.md).
