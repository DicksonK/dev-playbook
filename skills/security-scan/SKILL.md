---
name: security-scan
description: Scan a whole web app repository for security problems: dependencies, secrets in git history, private data leaks, live headers and a code review of the database rules and server code, then verify every finding before reporting it. Use when asked for a security scan or review of a repository. Not for reviewing a single diff (use a diff review for that).
---

# Security scan of a repository

Change nothing during the scan. Report first; fix only what the person picks.

1. **Dependencies.** Run the package manager's audit (`npm audit`, and
   `npm audit --omit=dev` for what ships). Note the count of known issues.
2. **Secrets in history.** Search every commit, not just the working tree:
   `git log --all -p | grep -E -o '<key patterns>' | sort | uniq -c`. Use
   patterns for JWTs (`eyJ...\.eyJ...`), provider keys (`sk-`, `AIza`,
   `GOCSPX-`, `ghp_`, `sb_secret_`), private key headers and your database host.
   Check that `.env*` (except the example) and private data folders were never
   committed: `git log --all --name-only --pretty=format: | sort -u | grep ...`.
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
     what is logged.
   Ask for findings ranked by severity, each with file and line, the concrete
   scenario and a fix, plus a short list of what was checked and sound.
6. **Verify before reporting.** Re-read the code for each medium or higher
   finding and reproduce it where you can (a few lines of Node for a parser
   bug, the SQL for a policy). Drop or downgrade what does not hold.
7. **Report.** Lead with the verdict. Then findings by severity in plain words:
   who can do what, and the fix. Then hosted settings you could not see and
   the person should confirm, and features not built yet (so not reviewed).
   Ask which to fix.
8. **When fixing.** Write the test first and watch it fail without the fix.
   Database changes go in a new migration: run all tests, dry-run it against
   the live database, apply it, and only then push the code that relies on it.
   Record each fixed rule in the project's decisions log.

See [Redirect after sign-in](../../patterns/safe-redirect-after-sign-in.md)
and [Removing someone closes every way back in](../../patterns/removing-access.md)
for two findings this process caught.
