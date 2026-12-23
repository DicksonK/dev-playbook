# Private PWA on Next.js and Postgres with row-level security

A shape that worked for an invite-only app used by a small trusted group, plus a
wider read-only audience, on phones that are often offline.

## Pieces

| Part | Choice | Why |
|---|---|---|
| App | Next.js App Router, server components, a few client components | Pages render on the server, so read-only pages need little JavaScript. |
| Data and auth | Postgres with row-level security (Supabase) | [Access rules live next to the data](../patterns/split-audience-data.md) and are testable. |
| Changes | Security-definer SQL functions, called from [one rules module](../patterns/one-rules-module.md) | One place for rules; the database has the last word. |
| Offline | Service worker caches the main page; [IndexedDB queue](../patterns/offline-first-queue.md) for actions | Works with no signal; nothing tapped is lost. |
| Maps | MapLibre with a public tile host, loaded only where needed | No API key in the browser; light pages stay light. |
| Assistant | MCP server script over the same rules module | Bulk edits and writing without a separate admin path. |
| Security headers | [Per-request nonce CSP](../patterns/csp-nonce-inline-scripts.md) from the request proxy, `noindex`, no third-party scripts | Private by default. |

## Shape

```
browser ── pages (server components) ── rules module ── SQL functions ── tables (RLS)
   │                                       ▲
   ├─ IndexedDB queue ── /api/journal ─────┤
   └─ service worker (offline copy)        │
assistant ── MCP server script ────────────┘
low-trust audience ── read-only page ── column-listed views (RLS)
```

## Practices that held up

- **Migrations plus an access test suite** run against an embedded Postgres in
  CI; a new table needs RLS, explicit grants and a test.
- **[Preview routes](../patterns/preview-routes.md) with `?now=`** for every screen, development only.
- **A decisions log** (`docs/decisions.md`): what was decided, when, by whom,
  and why. Agents read it before changing things.
- **Plain, small commits** with the requirement id in the message.
- **[Measure page weight](../patterns/page-weight-budget.md)** for the low-end page on every change to it.

## Check

- Turn on flight mode and open the app: the main page shows. Act, reconnect, and
  the action arrives once.
- Ask the database's API directly as the read-only audience: private columns and
  tables are refused, not just hidden on the page.
- Load each kind of page and read the console: no Content-Security-Policy errors.

See [hosting](hosting-vercel-supabase.md) for where each part runs and how a
change is deployed, and [Google sign-in](../patterns/google-sign-in-invite-only.md)
for sign-in and invites.
