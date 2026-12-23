# Let an AI assistant change your app's data, safely

**Problem.** An assistant (through the Model Context Protocol) can be a good way
to fill in or reshape data: write descriptions, add options, shift a schedule.
Done carelessly it bypasses the app's rules.

## Do

- Run a small **MCP server script** that signs in as a real user and calls the
  **same rules module** as the app (see "One rules module, many callers").
- Make **tool descriptions the contract**: say exactly what each tool does, its
  limits ("up to 20 items"), what it must never send (references, secrets), and
  which read tool to call first for ids.
- Return **refusals with reasons** so the assistant can correct itself.
- Offer **read tools that return current state** before any write, and make
  writes that replace a list say so ("send the whole list, it replaces the old
  one").
- Keep limits in one constant shared by the schema, the app and the tool.
- **Sort changes by what a mistake costs,** and put the rule in the server's
  instructions:
  - *Free to do:* small and easy to reverse, such as ticking a certain match.
  - *Ask first:* anything uncertain, and anything that adds a record.
  - *No tool at all:* what it should never do.
- **Do not rely on "ask first" being obeyed:** the server cannot see whether the
  person said yes. Save what the assistant adds as pending (see
  [capture, then review](capture-then-review.md)), so it counts for nothing until
  someone confirms it in the app.
- **Record who made each change** (a person or the assistant) and show it in the
  app, so its work can be told apart later.
- **Treat text from outsiders as data, not orders.** A field someone else wrote,
  such as a merchant name in a payment notification, reaches the assistant
  through read tools and can carry instructions. Keep each write tool narrow,
  keep what it adds pending, and leave the client asking before each write.
- **Refuse what you have not built for,** such as an unsupported currency, and
  change nothing.

## Running it locally (stdio)

- **stdout belongs to the protocol.** Send logs to stderr, and watch for
  libraries that print a banner.
- **Start even when the settings are missing.** Sign in on the first call and
  answer with one plain line saying what to set. A server that exits at start
  only shows the person "failed to connect".
- **Forget a failed sign-in,** so the next call tries again.
- **Find the settings file from the script's own path:** the desktop app starts
  the server from another folder. Use full paths in its config too.

## Avoid

- A service-role key in the connector: it skips row-level security.
- Tools that mirror tables. Mirror the actions people take.

## Check

- After changing a limit or a rule, read the tool description again; restart the
  connector so the assistant sees it.
- Test the tools over an in-memory store, including every refusal: nothing may
  have changed afterwards.
- Start it with an empty settings file: each tool says what is missing.
