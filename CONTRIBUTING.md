# Adding to the playbook

This repository is public and shared across projects. Agents and people working
on any project may add to it.

## Before you add something

- **Is it general?** Write the lesson, not the project. "Store times in UTC with
  the place's time zone" belongs here; "our March flight lands on the 8th" does
  not. Name no app, customer, person, place you visited, or account.
- **Is it nothing private?** No names, emails, addresses, booking or account
  numbers, keys, tokens, internal URLs, screenshots of real data, or text copied
  from a private repository. Examples use invented data.
- **Did it actually work?** Add what was tried and held up, or a mistake that
  cost real time. Not guesses.
- **Is it already here?** Improve the existing entry instead of adding a second.

## Where it goes

- A lesson about one problem: a file in `patterns/`, from
  [`templates/pattern.md`](templates/pattern.md).
- An interface element, in enough detail to rebuild it: a file in `design/`.
- The shape of a whole system: a file in `architecture/`.
- A repeatable workflow an agent should follow: a folder in `skills/` with a
  `SKILL.md` (front matter with `name` and `description`, then the steps), from
  [`templates/SKILL.md`](templates/SKILL.md).

Then add a line to the index in [README.md](README.md).

## Style

Short sentences, plain words, active voice. Lead with what to do. Say how to
check it worked. Keep code snippets small and generic.
