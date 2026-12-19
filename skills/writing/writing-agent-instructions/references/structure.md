# Structure

Read this when writing or restructuring the file. Six sections, each a heading and one-line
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

Work in this order:

1. Does the change need to exist, or does code here already do that? Match the files beside it.
2. Change what the task names, and each test, caller and doc that change would leave false.
3. Unasked limits, steps, wider access, refactors and fixes elsewhere go in the reply, not the diff.
4. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
5. Never cut <the project's guards, by name>, even to make a change smaller.
6. Write new behavior's test and see it fail before its code; the reply names what was skipped.

- Never <the costliest mistake>: <why, in a clause>; <what to do instead>.
- <A core standard>: <why>. <The symbol that does it right>.
- Ask the owner before <a gate>: <why>.
- Read `<doc>` before <a job only some runs do>.
- <Git, where it differs from defaults.>
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.

## Skills

Check every skill you have, not only these, and load each one that relates before editing.

- `<skill>`: <the work it covers, as the work arrives>.

## Subagents

Check every subagent you have, not only these, and use each at the moment its line names.

- `<subagent>`: before <the moment in the work>, have it <its job>.
```

- **Brief:** one sentence: what the project is and its stack at a high level, with its audience in a
  few words when it fits. Stakes go in Conventions beside their rule. Not a feature tour or history.
- **Project Layout:** see [Layout](layout.md). About ten lines.
- **Commands:** every command leaves the tree unchanged; give a rewriting script's check form. Put
  the fast check for one change first (one file, package or crate, with no coverage) and the full
  gate after it, each with how long it takes, so an agent runs the first while working and the
  gate once at the end. A slow one gets "run it in the background". A noisy one gets its quiet form
  or a filter (`--quiet`, `2>&1 | tail -n 40`), because every line it prints stays in the agent's
  context. Where agents run at once,
  say how each gets its own build directory, database and ports: shared ones slow or break
  each other's runs. A check that already fails gets "no new failures in the lines you change".
  The last line names the checks that must pass before work is done.
- **Conventions:** the working order, then five to twelve lines plus the git rules, each one line
  of 100 characters at most.
  A fact the layout already states is not repeated here. See
  [Conventions](conventions.md). Link `CONVENTIONS.md` in one line only when it exists.
- **Skills:** installed skills, in the project or for the user, about eight at most: those
  whose work arrives under another name, and any that cut across the rest, such as one for any text
  a person reads.
- **Subagents:** installed subagents the work should use, each as the moment and the job. A line
  that only says what one is for gets read and skipped.
- A test that pins other headings wins: keep them, and put these sections' lines under them.
