# Redirect after sign-in: parse the address, don't pattern-match it

**Problem.** Sign-in and second-factor pages often take a `next` address to go
to afterwards (`/verify?next=/settings`). If a crafted `next` can point to
another site, anyone can send a real link to your real app that ends on their
page, for example a fake "sign in again" form, right after the person has
proved who they are. String checks such as "starts with one `/`, not `//`, no
backslash" look safe but are not: browsers drop tabs and newlines from an
address before resolving it, so `/<tab>/evil.example` passes the check and
resolves to `https://evil.example/`.

## Do

- Refuse control characters and backslashes outright, then **parse** the
  address against a fixed placeholder origin and keep it only if the origin is
  unchanged:

  ```ts
  const BASE = "https://same-site.invalid";

  export function safeNextPath(next: string | null | undefined): string {
    if (!next || !next.startsWith("/") || /[\u0000-\u001f\u007f\\]/.test(next)) return "/";
    let url: URL;
    try {
      url = new URL(next, BASE);
    } catch {
      return "/";
    }
    return url.origin === BASE ? url.pathname + url.search + url.hash : "/";
  }
  ```

- Return the parsed path, not the original string, so what you redirect to is
  exactly what you checked.
- Where the list of places is short, allow only those (`/`, `/settings`, ...).
- Put the check in a small module with no framework imports, so a unit test
  can load it.

## Avoid

- `startsWith("/") && !startsWith("//")` on its own.
- Trusting the check because the server-side redirect looks safe: the browser
  resolves the address again, and that is where the tab trick works.

## Check

- Unit tests: `"/\t/evil.example"`, `"/\n/evil.example"`, `"//evil.example"`,
  `"/\\evil.example"` and `"https://evil.example"` all give `/`;
  `"/settings?tab=2"` is kept as it is.
- Run the test against the old check first and watch it fail.
