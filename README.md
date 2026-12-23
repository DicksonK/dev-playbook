# Dev playbook

What worked, written down so the next project starts further ahead. Patterns,
architecture notes and ready-to-use skills for AI coding agents, gathered from
real projects and kept general: nothing here is about one app, one person or
one customer.

> **Adding something?** Read [AGENTS.md](AGENTS.md) first: it is the checklist
> for agents and people coming from other projects.

## What is here

| Folder | What it holds |
|---|---|
| [`patterns/`](patterns/) | One lesson per file: the problem, what to do, what to avoid, how to check. |
| [`design/`](design/) | Interface elements that worked, in enough detail to rebuild them. |
| [`architecture/`](architecture/) | Shapes of whole systems that worked, and why. |
| [`skills/`](skills/) | Workflows written as [Claude Code skills](https://code.claude.com/docs/en/skills): copy a folder into `.claude/skills/` (one project) or `~/.claude/skills/` (every project). |
| [`templates/`](templates/) | Starting points for a new entry. |

## Index

**Patterns**
- [Offline-first actions that are never lost](patterns/offline-first-queue.md)
- [One rules module, many callers](patterns/one-rules-module.md)
- [Two audiences, one database: enforce it in the database](patterns/split-audience-data.md)
- [Times and time zones](patterns/time-zones.md)
- [Strict CSP with a few inline scripts](patterns/csp-nonce-inline-scripts.md)
- [Colour themes and dark mode with tokens](patterns/theme-tokens.md)
- [A page-weight budget for slow devices](patterns/page-weight-budget.md)
- [Designing for older and stressed users](patterns/accessible-for-everyone.md)
- [Don't ship a feature that promises more than it does](patterns/honest-features.md)
- [Let an AI assistant change your app's data, safely](patterns/ai-connector.md)
- [Preview routes: see every screen without signing in](patterns/preview-routes.md)
- [Google sign-in for an invite-only app](patterns/google-sign-in-invite-only.md)
- [Redirect after sign-in: parse the address, don't pattern-match it](patterns/safe-redirect-after-sign-in.md)
- [Removing someone closes every way back in](patterns/removing-access.md)
- [A switched-off feature must refuse, not only hide](patterns/switched-off-means-refused.md)
- [Check who is asking before doing work for them](patterns/check-access-before-work.md)
- [Two-way sync for records people edit](patterns/two-way-sync.md)
- [Capture automatically, count only after review](patterns/capture-then-review.md)
- [Let a phone automation post to your app, safely](patterns/device-key-endpoint.md)
- [An undo that checks before it restores](patterns/undo-that-checks.md)
- [Store where a number came from: estimates and actuals](patterns/estimates-and-actuals.md)
- [Match two lists: sure, possible, left over](patterns/matching-two-lists.md)
- [An import you can run again](patterns/rerunnable-import.md)

**Design**
- [The "new version is ready" update banner](design/update-banner.md)
- [Hold, then send: an undo for one-tap actions](design/hold-then-send.md)
- [A route line where "now" is always in view](design/route-line.md)
- [One markup, two layouts: cards on a phone, one band on a computer](design/one-markup-two-layouts.md)
- [Alternatives on a map, lettered to match the list](design/options-on-map.md)
- [Pull to see the sync status, pull further to sync](design/pull-to-show-status.md)
- [A detail panel that floats over a full-width table](design/floating-detail-panel.md)
- [Motion that says what just happened](design/motion-that-explains.md)
- [One bar for getting around: bottom on a phone, side rail on a bigger screen](design/bottom-bar-and-side-rail.md)
- [Don't shrink a sticky header: float a compact one over it](design/floating-compact-header.md)

**Architecture**
- [Private PWA on Next.js and Postgres with row-level security](architecture/private-pwa.md)
- [Local-first app: static files, a database on the device, no app server](architecture/local-first-spa.md)
- [Hosting: Vercel for the app, Supabase for the database and sign-in](architecture/hosting-vercel-supabase.md)

**Skills**
- [`mockups-first`](skills/mockups-first/SKILL.md): several mock-ups, the user picks, then build.
- [`look-before-shipping`](skills/look-before-shipping/SKILL.md): screenshot every changed screen, phone and desktop, light and dark, before calling it done.
- [`ship-in-small-steps`](skills/ship-in-small-steps/SKILL.md): one change, tested, recorded, committed and pushed at a time.
- [`security-scan`](skills/security-scan/SKILL.md): dependencies, secrets in history, live headers and a parallel review of database rules and server code, each finding verified before it is reported.
- [Skills from others worth installing](skills/from-others.md): Superpowers, Grill me, Socratic, Frontend design, Impeccable, Taste and UI UX Pro Max, linked with when to use each, which ones interview you, and how they fit together.

## Adding to it

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: one lesson per file, general
enough for any project, and nothing private.

## Licence

[MIT](LICENSE): use, change and share anything here, and keep the licence notice.
The skills linked in [Skills from others](skills/from-others.md) have their own
licences.
