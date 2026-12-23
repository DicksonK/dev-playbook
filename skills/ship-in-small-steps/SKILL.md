---
name: ship-in-small-steps
description: Use when finishing a change in a project the user ships often. Test, record the decision, commit only your own files, and push only when the user has said to.
---

# Ship in small steps

1. **Run the tests** (and the type check). Say the result.
2. **Record the decision** in the project's decisions log if something was
   decided: what, when, who asked, and why.
3. **Check what changed:** `git status` and the diff. Stage **only your own
   files**; leave the user's unrelated work alone.
4. **Commit** with a message that says what changed for the user, and why.
5. **Push only when asked.** If a database migration is part of the change and
   the code reads the new columns, ask for the migration to be applied first,
   then push.
6. **Report** the commit, what was checked, and anything left to do (restart a
   connector, apply a migration).
