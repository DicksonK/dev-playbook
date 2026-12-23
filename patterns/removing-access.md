# Removing someone closes every way back in

**Problem.** "Remove member" usually flips one flag. The person is out of that
table, but there are other doors: an invite that is still open for their
address, sessions that stay valid, the account itself, and data saved on their
device. A review of one invite-only app found that a person removed after a
re-invite (sent to change their role) could sign straight back in by using it.

## Do

- List every way in for your app and close each one in the same
  database transaction as the removal:
  - mark the membership removed (access checks read it on every request);
  - **withdraw any open invite for that address** on that space;
  - end their sessions, so the next request is signed out.
- Decide, and write down, what happens to what cannot be closed there:
  - **The sign-in account still exists** and can sign in to an empty app.
    Close the costly paths first (see
    [Check who is asking before doing work](check-access-before-work.md)); after
    that, an empty signed-in account can usually be accepted. If not, ban the
    account when its last membership goes, and lift the ban on a new invite.
    Prefer banning to deleting: deleting the account often cascades and
    erases the membership row that records the removal, and the name on
    their past entries.
  - **A copy saved for offline use** stays on their device. Delete it the
    moment the app learns they are signed out: when the sign-in page loads.
    Do it from that page itself with the browser's cache API
    (`caches.delete(name)`), not only by messaging the service worker, which
    may not be running. A phone that stays offline keeps the copy until it is
    next online; only its lock screen protects it until then. The cost: a
    person whose session expired and who then loses signal before signing in
    again has no offline copy.
- Keep the removal in one database function that the admin screen calls, so
  every caller gets all of it.

## Avoid

- Testing removal only by "they can no longer read the table". Test that they
  cannot come back too.
- Reactivating a removed member on invite claim without checking the invite
  was sent after the removal.

## Check

- Test: invite, join, re-invite with another role, remove, then try to claim.
  The claim gives nothing and they see nothing.
- Test: a fresh invite sent after the removal still works, so removal is not a
  permanent ban by accident.
- In a browser: put an entry in the offline cache, open the sign-in page, and
  check the cache is gone.
