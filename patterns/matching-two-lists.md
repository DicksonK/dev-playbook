# Match two lists: sure, possible, left over

**Problem.** Two lists describe the same events: a supplier's invoice and your
orders, a door log and your bookings. Dates differ by a day or two, amounts
repeat, and some items are split or merged. A matcher that always picks the
nearest answer makes mistakes nobody sees.

*How far this is proven: built and tested on invented cases, not yet through long
use on real lists.*

## Do

- **Return groups, not one answer:**
  - **Sure:** exact on every key field, within a small date window, and *nothing
    else fits either side*.
  - **Possible:** more than one fits, slightly off, just outside the dates, or
    several items add up to one. Give the reason with each.
  - **Left over,** on each side.
- **Apply only the sure ones without asking.** Show the rest with their reasons.
- **Use fixed rules in a pure function,** even when an AI model reads the
  document. The model extracts the lines; code decides what matches.
- **Run the passes from strongest to weakest,** and use each item once. Within a
  pass, take the closest date first.
- **Look for sums last,** in groups of two or three from leftovers within the
  date window. Wider searches are slow and find coincidences.
- **Compare money in whole cents,** and never match a refund to a purchase.
- **Check for records already waiting for review** before calling an item
  missing, or it gets added twice.
- **Compare totals too.** Matched items can still leave a difference.

## Avoid

- A "confidence 0.87" score. A reason in words can be checked.
- Promoting a possible match to sure because it is the only one left.

## Check

- A table of cases: two identical amounts on one day, one off by a cent, one just
  outside the dates, a split, a merge, a refund, a repeated line number.
- Every input appears exactly once in the output.

See also [capture, then review](capture-then-review.md) and
[an import you can run again](rerunnable-import.md).
