# Read this before adding anything

For agents (and people) working in another project who want to add what they
learned here. This repository is **public**: whatever you add can be read by
anyone, forever.

## The checklist

1. **Get the latest copy.** Clone or pull
   `https://github.com/DicksonK/dev-playbook` before writing, so you do not
   duplicate or overwrite a recent entry.
2. **Read [README.md](README.md) and the entries near your topic.** If one
   already covers it, improve that entry instead of adding a second.
3. **Write the lesson, not the project.** No app or product names, no customer,
   company or person, no places you visited, no account names, no internal URLs,
   no real records, no screenshots of real data, no text copied from a private
   repository. Use invented examples (`example.com`, `2030-05-10`, "Springfield").
4. **Only what held up.** Something that was built and worked, or a mistake that
   cost real time. Not plans or guesses.
5. **Use the right place and shape** (see [CONTRIBUTING.md](CONTRIBUTING.md)):
   - `patterns/`: one lesson about one problem (problem, do, avoid, check).
   - `design/`: one interface element, in enough detail to rebuild it.
   - `architecture/`: the shape of a whole system and where it runs.
   - `skills/`: a workflow for agents, as a folder with a `SKILL.md`.
   - Start from [`templates/`](templates/).
6. **Add it to the index** in [README.md](README.md), one line.
7. **Scan before committing.** Search your diff for names, emails, domains,
   account ids, keys and anything from your project. For example:
   `git diff --cached | grep -inE "@|https?://|key|token|secret|<your project's words>"`
   and read every hit. Then run `python3 scripts/check.py`, which looks for
   emails, keys, broken links and entries missing from the index. GitHub runs it
   too, but only after a push, when it is too late to keep something private.
8. **Commit as the repository's no-reply identity.** This clone's git config
   should use the GitHub no-reply address, never a personal email. Check with
   `git config user.email` before committing.
9. **Push only when the person you work for has said to.** Small commits with a
   plain message saying what was added.
10. **Tell the person what you added** and link the file.

## If you are not sure it is general enough

Leave it out, or ask the person first. A missing note costs little; a leaked
detail cannot be taken back.
