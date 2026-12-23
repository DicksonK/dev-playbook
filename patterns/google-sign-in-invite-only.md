# Google sign-in for an invite-only app

**Problem.** A private app needs sign-in that is easy for everyone (including
people who will never remember another password), sends no email, and lets in
only the people who were invited.

Google sign-in through Supabase Auth does this well: Google proves who the
person is, the app stores no passwords, and with public sign-up turned off an
uninvited Google account is simply turned away.

## 1. Google Cloud

1. Create (or pick) a Google Cloud project for the app.
2. **OAuth consent screen** (Google Auth Platform → Branding / Audience):
   - User type **External** (unless every user is in your own Google
     Workspace).
   - App name, support email, and the app's home page and privacy policy URLs.
   - Scopes: only `openid`, `email` and `profile`. These do not need Google's
     verification review.
   - **Publishing status:** while it is "Testing", only the test users you list
     can sign in. Publish it to "In production" before inviting real people.
3. **Credentials → Create OAuth client ID → Web application.**
   - Authorised redirect URI: **Supabase's callback, not your app's**:
     `https://<project-ref>.supabase.co/auth/v1/callback`
     (or your Supabase custom auth domain, if you set one up).
   - Authorised JavaScript origins are not needed for this server-side flow.
4. Copy the client ID and secret into Supabase (next step). Keep the secret out
   of the repository.

## 2. Supabase Auth settings

- **Providers → Google:** turn on, paste the client ID and secret.
- **Sign-ups:** turn **off** "Allow new users to sign up". Accounts are created
  only by an invite (below).
- **URL configuration:**
  - *Site URL:* the production address.
  - *Redirect URLs (allow-list):* `https://<your-site>/auth/callback`,
    `http://localhost:3000/auth/callback`, and the preview addresses you use.
    A redirect to anything not on the list falls back to the Site URL.
  - Be careful with wildcards on a shared domain such as `*.vercel.app`:
    anyone who can get a matching subdomain there could receive sign-in codes
    from a flow they started. Prefer exact addresses, or a domain you own.
- **Multi-factor:** turn on TOTP if admins will need a second step (below).

## 3. The app: two routes

**Start** (`/auth/google`, a route handler):

```ts
const { data, error } = await supabase.auth.signInWithOAuth({
  provider: "google",
  options: {
    redirectTo: new URL("/auth/callback", request.nextUrl.origin).toString(),
    queryParams: { prompt: "select_account" }, // phones are often signed in to several accounts
  },
});
const failed = new URL("/sign-in?problem=google", request.nextUrl.origin);
return NextResponse.redirect(error || !data.url ? failed : data.url);
```

Build `redirectTo` from the request's own origin, so the same code works on
localhost, previews and production. `NextResponse.redirect` needs a full address
too: a bare `"/sign-in"` throws "Please use only absolute URLs".

**Return** (`/auth/callback`, a route handler):

```ts
const { searchParams, origin } = request.nextUrl;
const code = searchParams.get("code");
if (!code) {
  // Supabase reports refusals here; "signup_disabled" means this Google
  // address was never invited.
  const problem = searchParams.get("error_code") === "signup_disabled" ? "not-invited" : "google";
  return NextResponse.redirect(new URL(`/sign-in?problem=${problem}`, origin));
}
const { error } = await supabase.auth.exchangeCodeForSession(code);
if (error) return NextResponse.redirect(new URL("/sign-in?problem=google", origin));
await supabase.rpc("claim_invites"); // turn open invites for this address into memberships
return NextResponse.redirect(new URL("/", origin));
```

Show each problem in plain words on the sign-in page: "That Google account
hasn't been invited. Sign in with the address your invite went to."

## 4. Invites that link to a Google account

- An admin records an **email address and a role**. Store the invite with an
  expiry (say 48 hours). No link, no token: there is nothing to forward or leak.
- In the same step, the server creates the account with the service-role key:
  `auth.admin.createUser({ email, email_confirm: true })`. Because sign-up is
  closed, this is what allows that person in. Treat "already exists" as fine.
- When the person signs in with Google using that address, Supabase links the
  Google identity to the existing account (same verified email).
- A database function `claim_invites()`, run in the callback, turns that
  address's open, unexpired invites into memberships, once. It reads the
  address from the **verified** account (`email_confirmed_at is not null`),
  never from anything the browser sends.
- Tell people to sign in with **the exact address** that was invited. A
  different Google account (a work account, an alias) is a different person to
  the app.

## 5. Sessions

- Use `@supabase/ssr` with cookies, and a request proxy that calls
  `supabase.auth.getUser()` on every request. `getUser()` asks the auth server,
  so deleting someone's sessions (removing them) signs them out on their next
  request. Do not trust `getSession()` alone on the server.
- Signed-out API calls get a `401` (an offline queue needs to hear "signed
  out"), and signed-out page visits a redirect to `/sign-in`.
- After sign-in, follow a `next` address only after **parsing** it and
  checking it stays on this site. A "starts with one `/`, no `//`, no
  backslash" check is not enough: a tab or newline slips past it. See
  [Redirect after sign-in](safe-redirect-after-sign-in.md).

## 6. A second step for admins

Google sign-in is enough for most people. For the few who can invite or remove
others, require an authenticator app (TOTP) and **enforce it in the database**:
admin functions check that the session's assurance level is `aal2` and refuse
otherwise. The page only decides what to show; the database decides what
happens.

## Avoid

- Putting your app's URL as the redirect URI in Google Cloud (it must be
  Supabase's callback).
- Leaving the consent screen in "Testing" and wondering why invited people get
  "access blocked".
- Emailing magic links or codes without a proper mail service set up: built-in
  test mailers are rate-limited and not meant for real users.
- Matching invites on an email address the browser submits.

## Check

- An invited address signs in and lands in the app; an uninvited Google account
  gets the "not invited" message; an expired invite does too.
- Sign-in works on localhost, a preview deployment and production.
- Removing someone signs them out on their next request, and an invite still
  open for them is withdrawn. See
  [Removing someone closes every way back in](removing-access.md).
- An admin action without the second step is refused by the database, not just
  hidden.
