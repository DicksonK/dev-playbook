# Store where a number came from

**Problem.** A value starts as an estimate (today's rate, a predicted time) and is
later replaced by the real one. With only the number stored, no code can tell
which it is, so a refresh overwrites a real figure or an estimate is taken for
fact.

## Do

- **Store the source beside the value:** for example `cost_source` as `exact`,
  `rate` or `invoiced`.
- **Store what the estimate was based on,** such as the day of the rate. An
  estimate made offline from an older rate can then be found and redone.
- **Keep the original input** (amount and unit) as well as the converted value,
  so it can always be worked out again.
- **Write down which source may replace which.** An actual replaces an estimate;
  an estimate never replaces an actual.
- **Say when an actual stops being true.** Changing the amount clears it;
  changing a note does not.
- **Leave it empty when there is no basis,** and show "waiting for a rate". Never
  store 0 or a made-up figure. Totals say how many items they leave out.
- **Record who supplied an actual** when that can be a person or an assistant.
- **Show the difference:** "about 42.80" for an estimate, "42.80" for an actual.

## Avoid

- Fetching inside a database transaction. Fetch first, then re-read the record
  before writing, in case it was edited meanwhile.
- Making someone wait for a rate to save. Wait a second or two, save without it,
  and fill it in at the next sync.

## Check

- Tests: a refresh leaves actuals alone; an old-rate estimate is redone once; an
  edit to the amount clears the actual, and an edit to the note does not.
