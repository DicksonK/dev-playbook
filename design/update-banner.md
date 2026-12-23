# "A new version is ready. Reload": the update banner

**What it is.** A thin bar across the top of the screen that appears when a
newer version of the app has been deployed while the app was open:

> A new version is ready. **Reload**

People keep a web app or installed PWA open for days. Without this, a phone can
run last week's code against this week's server, and bug fixes never reach the
people who need them. The bar fixes that without ever interrupting anyone.

## Which setup do you have?

The two need opposite service worker settings, so follow only one:

| Your app | How it learns of a new version | `skipWaiting()` |
|---|---|---|
| Pages come from a server | It asks a version endpoint (next section) | Call it in the worker, so the reload gets the new one |
| Static files, precached by the worker | [The service worker says so](#static-apps-let-the-service-worker-tell-you) | Never call it yourself; the Reload button does |

## Server-rendered apps: ask the server

```
build ──► every page carries its build id (baked in at build time)
open app ──► comes back to the screen / every hour
          ──► GET /api/version  (no-store)
          ──► server answers with the build id it is running now
          ──► different? show the bar.  Same, error, offline? show nothing.
tap Reload ──► ask the service worker to update ──► location.reload()
```

### 1. Bake a build id into the build

Use something that changes on every deploy. On Vercel, the commit SHA:

```ts
// next.config.ts
const buildId = process.env.VERCEL_GIT_COMMIT_SHA ?? `local-${Date.now()}`;
export default { env: { NEXT_PUBLIC_BUILD_ID: buildId } };
```

`NEXT_PUBLIC_` makes it part of the page's JavaScript, so an open page knows
which build it came from.

### 2. A tiny endpoint that says what the server runs now

```ts
// app/api/version/route.ts
export const dynamic = "force-dynamic";
export function GET() {
  return NextResponse.json(
    { buildId: process.env.NEXT_PUBLIC_BUILD_ID ?? null },
    { headers: { "Cache-Control": "no-store" } },
  );
}
```

`no-store` matters: a cached answer would hide the new version.

### 3. A careful comparison

```ts
export async function newVersionAvailable(current: string | undefined, fetchVersion = () =>
  fetch("/api/version", { cache: "no-store", credentials: "same-origin" })): Promise<boolean> {
  if (!current) return false;
  try {
    const response = await fetchVersion();
    if (!response.ok) return false;              // signed out, server error
    const body = await response.json();          // a wi-fi login page is not JSON
    return typeof body.buildId === "string" && body.buildId !== current;
  } catch {
    return false;                                 // offline, timeout
  }
}
```

**Anything short of a clear answer counts as "no update",** so the bar never
appears by mistake (hotel wi-fi sign-in pages, being signed out, no signal).
Take `fetchVersion` as a parameter so the function can be unit-tested.

### 4. When to ask

- When the app **comes back to the screen** (`visibilitychange` to `visible`):
  the moment people return to a long-open app.
- **Every hour** while it stays visible.
- **Not when offline** (`navigator.onLine` false).

### 5. The bar

```tsx
if (!ready) return null;
return (
  <div className="update-bar" role="status">
    <span>A new version is ready.</span>
    <button type="button" className="link" onClick={reload}>Reload</button>
  </div>
);
```

- `role="status"` so screen readers announce it once, politely.
- **Never reload by itself.** Someone may be typing a note or halfway through
  an action. The bar waits for the tap.
- Put it at the very top, above everything, and pad for the notch:
  `padding-top: calc(0.5rem + env(safe-area-inset-top))`.
- Use the app's "now" or highlight colour with its matching text colour, so it
  is noticed but not alarming. One line, short words, no "error" styling.

### 6. Reload through a fresh service worker

```ts
async function reload() {
  const registration = await navigator.serviceWorker?.getRegistration().catch(() => undefined);
  await registration?.update().catch(() => {});
  window.location.reload();
}
```

If the service worker itself changed, `update()` fetches it first, and with
`skipWaiting()` + `clients.claim()` in the worker the reload is served by the
new one. Anything waiting in an offline queue (IndexedDB) survives the reload.

## Static apps: let the service worker tell you

An app served as static files with a precaching service worker needs no version
endpoint: a new release *is* a new service worker. With `vite-plugin-pwa`, set
`registerType: "prompt"`, so the new version downloads and then waits:

```tsx
const { needRefresh: [ready], updateServiceWorker } = useRegisterSW({
  onRegisteredSW(_url, registration) {
    if (!registration) return;
    const ask = () => { if (navigator.onLine) registration.update().catch(() => {}); };
    setInterval(ask, 60 * 60 * 1000);
    document.addEventListener("visibilitychange", () => {
      if (document.visibilityState === "visible") ask();
    });
  },
});
// The same bar; its button calls updateServiceWorker(true)
```

- The bar shows only once the new files are **on the device**, so Reload is quick.
- Do not call `skipWaiting()` yourself here, unlike in section 6: the button does it. Taking over
  early can leave an open page asking for files that are gone.
- The checks matter. Without them, an installed app can keep running its old copy
  until it is fully closed.

## Also

- Show the version (the first 7 characters of the build id) somewhere quiet,
  such as the account page, so people can tell you what they are running.
- In development the id changes on every build; that is fine.

## Check

- Unit tests for the comparison: same id, different id, non-JSON answer, 401,
  network error.
- Deploy twice with a phone left open on the app: switching back to it shows
  the bar; tapping Reload brings the new version; nothing typed is lost before
  the tap.
