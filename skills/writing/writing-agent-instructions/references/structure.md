# Structure

Read this when writing or restructuring the file. Five sections, each a heading and one-line
bullets. Adapt every line to the project and keep it true of its code.

```markdown
# AGENTS

<What the project is and its stack: languages, frameworks, storage, how the parts connect.>

## Project Layout

- `<entry point>`: <what starts here>.
- `<folder or module>`: <what it owns>.

## Commands

- Run tests: `<command>`
- Lint: `<command>`
- Run the app: `<command>`
- Done when `<the checks>` pass.

## Conventions

- Never <the costliest mistake>: <why, in a clause>; <what to do instead>.
- <A core standard>: <why>. <The symbol that does it right>.
- Ask the owner before <a gate>: <why>.
- Read `<doc>` before <a job only some runs do>.
- Match the files beside the one you change before adding anything new.
- Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
- Never cut <the project's guards, by name>, even to make a change smaller.
- New behavior gets a test seen failing first; the reply names what was skipped.
- <Git, where it differs from defaults.> `CLAUDE.md` is an identical copy; change both.

## Skills

Check every skill you have and load each one that relates, before editing.

- `<skill>`: <the work it covers, as the work arrives>.
```

- **Brief:** one sentence: what the project is and its stack at a high level, with its audience in a
  few words when it fits. Stakes go in Conventions beside their rule. Not a feature tour or history.
- **Project Layout:** see [Layout](layout.md). About ten lines.
- **Commands:** every command leaves the tree unchanged; give a rewriting script's check form. A
  slow one gets "run it in the background". A check that already fails gets "no new failures in
  the lines you change". The last line names the checks that must pass before work is done.
- **Conventions:** five to twelve lines, each one line of 100 characters at most, reason included.
  A fact the layout already states is not repeated here. See
  [Conventions](conventions.md). Link `CONVENTIONS.md` in one line only when it exists.
- **Skills:** only skills installed in the repository's skills folder, about eight at most: those
  whose work arrives under another name, and any that cut across the rest, such as one for any text
  a person reads.
- A test that pins other headings wins: keep them, and put these sections' lines under them.
