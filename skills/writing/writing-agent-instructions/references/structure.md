# Structure

Read this when writing or restructuring the file. Five sections, each a heading and one-line
bullets. Adapt every line to the project and keep it true of its code.

```markdown
# AGENTS

<What the project is.> <Its core audience, and what it is designed to do for them.> <The one or
two facts every rule follows from, such as what it must never break.>

## Project Layout

- `<entry point>`: <what starts here>.
- `<folder or module>`: <what it owns>.

## Commands

- Run tests: `<command>`
- Lint: `<command>`
- Run the app: `<command>`

## Conventions

- Never <the costliest mistake>: <why, in a clause>; <what to do instead>.
- <A core standard>: <why>. <The symbol that does it right>.
- Ask the owner before <a gate>: <why>.
- Read `<doc>` before <a job only some runs do>.
- Match the files beside the one you change before adding anything new.
- Make the smallest complete change: finish every place it reaches; never cut <guards, by name>.
- New behavior gets a test seen failing first; the reply names what was skipped.
- Commit only when asked, with no agent name. `CLAUDE.md` is an identical copy; change both.

## Skills

Check every skill you have and load each one that relates, before editing.

- `<skill>`: <the work it covers, as the work arrives>.
```

- **Brief:** two to four sentences: a high-level overview with the core audience, so an agent knows
  what the project is designed for. Not a feature tour, the history or the team.
- **Project Layout:** see [Layout](layout.md). About ten lines.
- **Commands:** every command leaves the tree unchanged; give a rewriting script's check form. A
  slow one gets "run it in the background".
- **Conventions:** five to twelve lines, each one line of about 100 characters at most. See
  [Conventions](conventions.md). Link `CONVENTIONS.md` as one
  line here only when it exists.
- **Skills:** only skills installed in the repository's skills folder, about eight at most: those
  whose work arrives under another name, and any that cut across the rest, such as one for any text
  a person reads.
- A test that pins other headings wins: keep them, and put these sections' lines under them.
