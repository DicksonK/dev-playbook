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

## Avoid

- A service-role key in the connector: it skips row-level security.
- Tools that mirror tables. Mirror the actions people take.

## Check

- After changing a limit or a rule, read the tool description again; restart the
  connector so the assistant sees it.
