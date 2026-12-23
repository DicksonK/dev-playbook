# A switched-off feature must refuse, not only hide

**Problem.** A feature is turned off with a setting, and the page stops showing
its form or button. The server code behind it is still built and still answers.
Server actions, API routes and callback pages can be called directly, without
the page, so "hidden" is not "off". A security review of one app found an
emailed-code sign-in, hidden for months, that anyone could still use to send
codes to the app's users.

## Do

- Read the setting from **one small module**, and use it everywhere the
  feature can be reached:
  - the page, to hide the form;
  - every server action and API route of the feature, to refuse;
  - the page a link from the feature lands on (an email link, a callback);
  - the list of paths that skip the sign-in gate, so a switched-off page is
    not public.
- Refuse in plain words ("Sign in with Google.") or redirect somewhere useful.
- When you switch a feature off, also switch it off at the provider if you can
  (an email sender, a webhook), after checking nothing else depends on it.

## Avoid

- Guarding only the component that renders the form.
- A public path that stays in the "no sign-in needed" list after its feature
  is gone.

## Check

- With the setting off, call each action or route directly (`curl`, or the
  framework's action endpoint) and see it refused.
- With the setting off, the feature's landing page redirects instead of
  rendering.
