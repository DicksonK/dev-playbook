---
name: security-scan
description: Scan a whole web app repository for security problems: dependencies, secrets in git history, private data leaks, live headers and a code review of the database rules and server code, then verify every finding before reporting it. Use when asked for a security scan or review of a repository. Not for reviewing a single diff (use a diff review for that).
---

# Security scan of a repository

Change nothing during the scan. Report first; fix only what the person picks.

1. **Dependencies.** Run the package manager's audit (`npm audit`, and
   `npm audit --omit=dev` for what ships). Note the count of known issues.
   Sort each one by where the code runs: shipped to users, build only, or a
   local script run by hand on your own files. Read the version the audit's
   fix would install: it is sometimes an old major release, a downgrade. Then
   don't run `npm audit fix`; wait for an upstream fix or drop the package.
2. **Secrets in history.** Search every commit, not just the working tree:
   `git log --all -p | grep -E -o '<key patterns>' | sort | uniq -c`. Use
   patterns for JWTs (`eyJ...\.eyJ...`), provider keys (`sk-`, `AIza`,
   `GOCSPX-`, `ghp_`, `sb_secret_`), private key headers and your database host.
   Check that `.env*` (except the example) and private data folders were never
   committed: `git log --all --name-only --pretty=format: | sort -u | grep ...`.
   List the files your own scripts write with a key inside (a device's setup
   file, an exported config). Their extension should be ignored, not only
   their usual folder, since a script may be pointed at the repository:
   `git check-ignore -v some/path/sample.<ext>`.
3. **Private data copied into code.** If the project keeps real data in an
   ignored folder, take its distinctive lines and look for them in tracked
   files. Print only file names and counts, then look at each match yourself.
   Generic strings (a time zone, a city) are fine.
4. **The live site.** With `curl`, check that pages and APIs without sign-in
   redirect or answer 401, that development-only routes are closed, and that
   the headers include a CSP, HSTS, frame-deny, a referrer policy and
   `noindex` if the app is private.
5. **Code review, in parallel.** Hand two read-only reviewers a narrow brief
   each, with the project's own security rules quoted:
   - **Database:** every table has row-level security, grants are minimal,
     views expose only intended columns, every `SECURITY DEFINER` function
     sets `search_path` and checks the caller, nothing lets a user change
     their own role or reach another tenant, and removal closes every way
     back in.
   - **Server:** request gating and which paths skip it, every route and
     server action (authentication, authorisation, input validation, CSRF),
     the service-role key's reach, redirects after sign-in, SSRF in server
     fetches, `dangerouslySetInnerHTML`, offline caches after sign-out, and
     what is logged. If there is an AI connector: which text written by
     outsiders (a merchant name, an email subject) reaches it through read
     tools, and what its write tools could change if that text gives orders.
   Ask for findings ranked by severity, each with file and line, the concrete
   scenario and a fix, plus a short list of what was checked and sound.
6. **Verify before reporting.** Re-read the code for each medium or higher
   finding and reproduce it where you can (a few lines of Node for a parser
   bug, the SQL for a policy). Drop or downgrade what does not hold.
7. **Report.** Lead with the verdict. Then findings by severity in plain words:
   who can do what, and the fix. Then hosted settings you could not see and
   the person should confirm, and features not built yet (so not reviewed).
   Ask which to fix. If asked to explain the low ones, give each the same
   four parts: what happens, who could trigger it, how likely, and the fix
   with its size. Then recommend an order by real-world exposure (a lost
   phone beats a scripted attack by someone you invited), not by severity
   label alone.
8. **When fixing.** Write the test first and watch it fail without the fix.
   Database changes go in a new migration: run all tests, dry-run it against
   the live database, apply it, and only then push the code that relies on it.
   Record each fixed rule in the project's decisions log. When the fix
   changes what a browser does (a cache cleared, a redirect), check it in a
   headless browser too, not only in unit tests.
9. **Findings the person accepts.** Write each one in the decisions log as
   accepted on purpose, with why and what would make you revisit it ("if
   anything is ever shown to any signed-in person"). An accepted risk with no
   note looks like an oversight to the next reviewer.

Findings this process caught:
[Redirect after sign-in](../../patterns/safe-redirect-after-sign-in.md),
[Removing someone closes every way back in](../../patterns/removing-access.md),
[A switched-off feature must refuse, not only hide](../../patterns/switched-off-means-refused.md)
and [Check who is asking before doing work for them](../../patterns/check-access-before-work.md).
