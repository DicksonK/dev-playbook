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
   - **Another session or person may be working in the same folder.** A file
     you changed can hold their edits too, and those edits may need new files
     of theirs that you are not committing. Read the staged diff of every
     shared file. Commit only your lines when theirs are unfinished.
   - **Build and test the commit, not the folder.** The folder has files the
     commit lacks. Check out the commit in a temporary worktree
     (`git worktree add /tmp/check <sha>`), run the type check, tests and
     build there, then remove it. A build that passes locally and fails on the
     host is usually this.
   - Better still, give each parallel session its own worktree from the start.
4. **Commit** with a message that says what changed for the user, and why.
5. **Push only when asked.** If a database migration is part of the change and
   the code reads the new columns, ask for the migration to be applied first,
   then push.
6. **Report** the commit, what was checked, and anything left to do (restart a
   connector, apply a migration).

## When the feature is big

1. **Split it into batches** that are each useful alone, easiest first. Agree the
   whole design once, then the look of each batch before building it.
2. **Within a batch, build the sums first** as tested functions, then the screens.
3. **Review each batch before starting the next,** with fresh eyes, on invented
   data that behaves like the real thing: uneven dates, refunds, missing values,
   a busy month, an empty one. Tidy samples hide wrong rules.
4. **Check that figures agree across screens.** The same total worked out in two
   places is where mistakes show.
5. **Fix what the review found in its own commit,** and record any rule that
   changed because of it.
6. **Do not show unfinished parts as working.** Mark them "coming soon" or leave
   them out.
