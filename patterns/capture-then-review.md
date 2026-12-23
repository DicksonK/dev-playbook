# Capture automatically, count only after review

**Problem.** Records that arrive by themselves (from a phone alert, a scan, an
import, an assistant) save typing but are sometimes wrong: a guessed category, a
duplicate, something that is not a record at all. If they count at once, one bad
guess quietly spoils every total.

## Do

- **Save the record as `pending`.** It becomes `confirmed` or `skipped` when a
  person decides. Only confirmed records count.
- **Put "does it count?" in one helper** and route every total, list, chart and
  balance through it. This is the step most easily missed on a new screen.
- **Say that something is waiting** wherever a missing record would confuse: a
  badge, "3 waiting for review" on the summary.
- **Make a guess look like a guess:** its own outline or colour, plus the reason
  ("Guess: usual for Corner Bakery"). Picking it, or anything else, makes it a
  choice.
- **Guess from the person's own history first.** No history, no guess: ask.
- **Ask the blocking question first.** If it looks like a duplicate, show only
  "Same one" / "Both are real" until that is answered.
- **Let bulk confirm take only the certain ones,** and say why a record was left
  out. Afterwards list what was confirmed, with Undo.
- **Make skip reversible:** keep skipped records in a "skipped recently" list.

## Avoid

- A placeholder value that looks real. If the sender did not say which account
  it was, store "not known" and block confirming until someone picks one.
- Checking duplicates only against confirmed records. Two pending copies are
  duplicates too, and still are after the first one is confirmed.
- Letting the bulk button include anything with an open question.

## Check

- A test per screen: adding a pending record changes no total.
- Send the same thing twice, confirm the first, and open the second: it still
  asks.
