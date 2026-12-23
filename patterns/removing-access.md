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
  - the sign-in account still exists and can sign in to an empty app; ban or
    delete it if that matters;
  - a copy saved for offline use stays on their device until the app next
    loads online and finds them signed out.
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
