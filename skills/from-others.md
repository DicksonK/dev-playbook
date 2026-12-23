# Skills from others worth installing

Skills other people maintain. They are linked, not copied: they change often,
and each has its own licence. Install from the source, and check its README for
the current install command.

| Skill | Source | Licence | Reach for it when |
|---|---|---|---|
| Superpowers | [obra/superpowers](https://github.com/obra/superpowers) | MIT | Planning, debugging, test-driven work, checking before calling something done. |
| Grill me | [mattpocock/skills](https://github.com/mattpocock/skills) (`skills/productivity/grill-me`) | See repo | A plan has many open decisions and you want them settled before building. |
| Socratic | [neurofoo/agent-skills](https://github.com/neurofoo/agent-skills) (`socratic`); install the collection with `npx skills add neurofoo/agent-skills` | See repo | You want your reasoning questioned, not a plan settled: a decision, a strategy, an argument, code or not. |
| Frontend design | Anthropic, in [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) (`plugins/frontend-design`); install with `/plugin install frontend-design@claude-plugins-official` | Apache 2.0 | Building or reshaping a UI and you want a clear aesthetic direction and type choices instead of templated defaults. A light first step. |
| Impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) · [impeccable.style](https://impeccable.style) | Apache 2.0 | Designing, critiquing, auditing or polishing a frontend. |
| Taste | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) (`design-taste-frontend`) | See repo | A page has to look distinctive rather than generic: landing pages, portfolios, product pages. |
| UI UX Pro Max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | You need grounded choices: palettes, font pairings, UX guidelines, chart types, stack-specific advice. |

## Skills that interview you

Three of these ask the questions instead of giving answers. Pick by what needs
the questioning:

- **A plan you are about to build:** Grill me. One decision at a time, numbered,
  with a suggested answer for each, until nothing is left open.
- **An idea that is not yet a design:** Superpowers' brainstorming. Questions one
  at a time to shape the idea, then a short design to agree on.
- **Your reasoning itself:** Socratic. It clarifies the claim, probes the
  assumptions and the evidence, follows the implications, weighs other views,
  then steelmans the opposite case before a synthesis.

## How they fit together

1. **Settle the plan.** Run Grill me on the idea, or Superpowers' brainstorming
   and plan-writing skills, until the open decisions are answered. If the doubt
   is about whether the idea is right at all, start with Socratic.
2. **Find a direction.** For visual work, use Frontend design for a light
   steer, or Impeccable, Taste or UI UX Pro Max for a fuller one, to shape
   options, then this playbook's
   [`mockups-first`](mockups-first/SKILL.md) to show several and let the person
   pick.
3. **Build in small, tested steps.** Superpowers' test-driven development skill
   helps here; its systematic debugging skill when a cause is not obvious.
4. **Check before calling it done.** This playbook's
   [`look-before-shipping`](look-before-shipping/SKILL.md), and Superpowers'
   verification skill.
5. **Ship.** [`ship-in-small-steps`](ship-in-small-steps/SKILL.md).

## Notes from using them

- **Pick one design skill per piece of work.** Frontend design, Impeccable,
  Taste and UI UX Pro Max each bring a point of view; mixing them on one screen pulls it in
  different directions.
- **Design skills serve the brief, not the other way round.** An app with an
  established look (colours, fonts, components) should keep it; use the skill
  to sharpen within it, not to restyle.
- **Treat automatic design warnings as prompts to look.** A hook that flags a
  pattern (say, an accent border down one side of a rounded box) can fire on
  something intended, such as the edge between a side menu and the page. Check
  the case, then fix it or mark it as an exception with a reason.
- **Data-backed skills help with options.** A searchable set of palettes and
  font pairings is a quick way to draft several themes or type choices for a
  person to compare.
- **Some skills run hooks at the end of a turn** (Taste runs a build check, for
  example). Expect them, and read what they report.
- **User-invoked skills stay user-invoked.** Grill me (`/grill-me`) and Socratic
  (`/socratic`) are meant to be started by the person; agents should suggest
  them, not start them.
