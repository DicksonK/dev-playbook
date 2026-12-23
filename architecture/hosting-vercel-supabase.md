# Hosting: Vercel for the app, Supabase for the database and sign-in

A setup that is cheap to run, deploys on every push, and keeps the database's
access rules in one place. Written for a Next.js app; most of it holds for any
server-rendered framework.

## Who does what

| Piece | Where it runs | Notes |
|---|---|---|
| The web app | **Vercel**, connected to the GitHub repository | Every push to `main` deploys production; every other branch and pull request gets a preview deployment with its own URL. |
| Database | **Supabase** Postgres | Row-level security on every table; schema changes are migration files in the repository. |
| Sign-in | **Supabase Auth** | Google as the identity provider (see [the sign-in pattern](../patterns/google-sign-in-invite-only.md)); public sign-up turned off. |
| Scheduled or admin jobs | Scripts run locally, or a scheduled function | They use the service-role key; never the browser. |

Pick the Supabase region nearest the people who use the app, and put the Vercel
functions in the same region (project settings), so each request is one short
hop.

## Keys and environment variables

- `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY`: the project
  URL and the anonymous key. Safe to be public: everything they can reach is
  governed by row-level security.
- `SUPABASE_SERVICE_ROLE_KEY`: **server only**. It bypasses row-level security.
  Use it only for the few things that need an admin (creating an account for an
  invited address, imports), never in code that a page or the browser can reach.
- Set them in Vercel's project settings for Production and Preview (Preview
  can point at a separate Supabase project so test data stays apart), and in
  `.env.local` for development. Keep `.env.local` out of git and commit an
  `.env.example` with the names and empty values.

## The browser talks only to your own server

All reads and writes go through the app's server (server components, route
handlers, server actions), using a Supabase client that acts **as the signed-in
user** (`@supabase/ssr`, session in HTTP-only cookies). The browser never calls
Supabase directly. This means:

- the Content-Security-Policy can say `connect-src 'self'`;
- every query is still subject to row-level security, because the server acts
  as the person, not as an admin;
- one request proxy (Next.js middleware / `proxy.ts`) refreshes the session
  cookie on every request and redirects signed-out visitors.

## Deploying a change that touches the database

Order matters when code reads a column that does not exist yet:

1. Write the migration in `supabase/migrations/`, with row-level security,
   explicit grants and an access test.
2. Run the tests locally (they apply every migration to an embedded Postgres).
3. **Apply the migration first:** `supabase link` once, then
   `supabase db push --remote --dry-run` to see what would run, then
   `supabase db push --remote`.
4. **Then push the code** to `main`; Vercel deploys it.

Pushing the code first breaks every page that reads the new column until the
migration lands. A change that only adds something unused can go in either
order.

**`--remote` is what reaches the hosted database.** From version 3 of the
Supabase CLI, `supabase db push` on its own updates the local database in Docker,
so production stays unchanged. Leave `--remote` off only when local is what you
mean. Version 2 was the other way round: plain `db push` went to the linked
project, and `--local` chose Docker. Check with `supabase --version`. To see what
the hosted database has, run `supabase migration list --remote`.

**Apps that keep data on the device** raise the stakes. If the new version sends
a column the database lacks, every save to that table is refused and waits on the
device. Nothing is lost if the queue keeps refused changes, but nothing arrives
until the migration is applied, and other people see stale data. Also:

- Old versions stay open for days, so a migration must suit **both the old and
  the new app**: add columns that are nullable or have a default, and do not
  rename or drop one until no old version is left.
- Say in the change's notes what will wait if the migration is late.

## Static apps

Without a server of your own, the browser calls Supabase directly, so the section
above on the browser talking only to your server does not apply. See
[local-first app](local-first-spa.md). On Vercel it needs a rewrite of all paths
to `/index.html`, the security headers set in the project's configuration, and
the Supabase address in the policy's `connect-src`.

## Caching and privacy

- Signed-in pages carry private data: send `Cache-Control: private, no-store`
  and render them per request (they also carry a CSP nonce).
- Mark every page `noindex` (a `robots` meta tag and an `X-Robots-Tag` header).
- Leave Vercel's analytics and speed insights off unless the people using the
  app have agreed to them.
- A service worker may keep an offline copy of a signed-in page; do not let it
  cache a loading shell or a redirect as if it were the page.

## Telling open apps a new version is out

Expose the build id (on Vercel, the git commit SHA in
`VERCEL_GIT_COMMIT_SHA`) from a small endpoint. The open app asks for it when it
comes back to the screen and now and then, and offers "A new version is ready.
Reload" when it differs. Never reload on its own: someone may be typing.

## Check

- A preview deployment of a branch signs in and loads (its URL is on the
  sign-in allow-list).
- The production site loads with the service-role key absent from every
  client bundle (search the built `.next/static` for the key's start).

See also [the update banner](../design/update-banner.md), for apps left open
across a deploy, and the [`security-scan` skill](../skills/security-scan/SKILL.md).
