# Local-first app: static files, a database on the device, no app server

A shape that worked for a private app used by a very small group who add and
edit records all day, often with no signal.

## Pieces

| Part | Choice | Why |
|---|---|---|
| App | Vite, React and TypeScript, built to static files | Opens from the device; nothing to render on a server. |
| Data on the device | IndexedDB through Dexie, with live queries | Screens read only local data, so they are instant and work offline. |
| Sync | A small engine of your own: outbox, pull, push | See [two-way sync](../patterns/two-way-sync.md). |
| Server | Postgres with row-level security (Supabase), called from the browser | The access rules are the back end. |
| Automations | Narrow SQL functions with a key per device | See [device keys](../patterns/device-key-endpoint.md). |
| Assistant | A local MCP server that reuses the app's modules | See [AI connector](../patterns/ai-connector.md). |
| Hosting | Any static host | A rewrite to `index.html`, and security headers. Tell people about [new versions](../design/update-banner.md#static-apps-let-the-service-worker-tell-you). |

## Shape

```
screens ── live queries ── IndexedDB ── outbox ──► sync ◄──► Postgres (RLS)
                                                               ▲      ▲
phone automation ── one SQL function, device key ──────────────┘      │
assistant ── local MCP server, signed in as a person ─────────────────┘
```

## This, or the server-rendered shape?

| Choose this when | Choose [the server-rendered PWA](private-pwa.md) when |
|---|---|
| Everyone may see all the data on their device | Audiences see different things |
| People edit offline, not only view | Offline is mostly reading and a few actions |
| The full data set fits on a phone | The data is large |
| Everyone installs the app | Some only open a light, read-only page |

## Practices that held up

- **Screens never wait for the network.** They read and write IndexedDB; sync
  runs beside them.
- **Open with the remembered person at once** and check the session in the
  background. Only a clear "signed out" ends it: a timeout, a 429 or a 5xx does
  not.
- **All sums are pure functions** over plain records. The app, the import's
  checks and the assistant's tools share them, so figures agree.
- **Keep shared modules free of browser imports,** so Node can load them.
- **Every new field needs two migrations:** the server's, and an IndexedDB
  version that fills it in on rows already on the device.
- **Read by index once history grows.** A badge that counts waiting records
  should not load every record.
- **Test the access rules** against the real migrations in an embedded Postgres.

## The cost

- The browser talks to the database directly, so **row-level security is the only
  wall.** Only the public key may ship, and the Content-Security-Policy must
  allow the database's address in `connect-src`.
- Private data sits on the device. Signing out must clear it.
- You own the sync engine. It is small, but it needs the most careful tests.

## Check

- Flight mode, close the app, open it: everything is there, and an edit is kept.
- The built files contain no service key.
