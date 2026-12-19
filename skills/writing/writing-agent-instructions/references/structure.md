# Structure

Read this when writing or restructuring the file. Six sections, each a heading and one-line
bullets or numbered steps. Adapt every line to the project and keep it true of its code.

```markdown
# AGENTS

<What the project is and its stack: languages, frameworks, storage, how the parts connect.>

## Project Layout

- `<entry point>`: <what starts here>.
- `<folder or module>`: <what it owns>.

## Commands

- Fast check for one change: `<command>`, <seconds>.
- Full gate: `<command>`, <minutes>; run it in the background.
- Run the app: `<command>`

## Workflow

1. Does the change need to exist, or does code here already do that? Match the files beside it.
2. Load every skill that fits the work before editing: the skills below, then check every other
   skill you have and load each one that relates.
   - `<skill>`: <the work it covers, as the work arrives>.
3. Change what the task names, and each test, caller and doc that change would leave false.
4. Unasked limits, steps, wider access, refactors and fixes elsewhere go in the reply, not the diff.
5. Build only what is needed, as plainly as it works: no abstraction or option it doesn't need.
6. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
7. Never cut <the project's guards, by name>, even to make a change smaller.
8. Write new behavior's test and see it fail before its code.
9. Use the subagents below where they fit: have the one for the change review the diff once, and
   fix what is in scope; check every other subagent you have and use each one that fits.
   - `<subagent>`: <the moment and the job>.
10. Run the fast check while working and the full gate once, at the end.

## Rules

- Never <the costliest mistake>: <why, in a clause>; <what to do instead>.
- <A core standard>: <why>. <The symbol that does it right>.
- Ask the owner before <a gate>: <why>.
- Read `<doc>` before <a job only some runs do>.
- <Git, where it differs from defaults.>
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.

## Done when

- The full gate passes on the final tree.
- <A finish step only this project has: a docs page, a migration check, a benchmark.>
- Each Workflow step was followed, checked once; the reply names any skipped, and why.
```

- **Brief:** one sentence: what the project is and its stack at a high level, with its audience in a
  few words when it fits. Stakes go in Rules beside their rule. Not a feature tour or history.
- **Project Layout:** see [Layout](layout.md). About ten lines.
- **Commands:** every command leaves the tree unchanged; give a rewriting script's check form. Put
  the fast check for one change first (one file, package or crate, with no coverage) and the full
  gate after it, each with how long it takes, so an agent runs the first while working and the
  gate once at the end. A slow one gets "run it in the background". A noisy one gets its quiet form
  or a filter (`--quiet`, `2>&1 | tail -n 40`), because every line it prints stays in the agent's
  context. Where agents run at once,
  say how each gets its own build directory, database and ports: shared ones slow or break
  each other's runs. A check that already fails gets "no new failures in the lines you change".
- **Workflow:** the order in SKILL.md section 4, word for word but for the angle brackets. Step 2
  lists every installed skill for the stack, then for the project's other regular work, however
  many that is. Step 9 lists every subagent the work should use. Both lists end by sending the
  agent on to check the rest. Leave out step 9 when no subagent is installed.
- **Rules:** five to twelve lines plus the git rules, each one line of 100 characters at most.
  A fact the layout already states is not repeated here. See
  [Conventions](conventions.md). Link `CONVENTIONS.md` in one line only when it exists.
- **Done when:** three to six lines, each a check an agent can see pass. The full gate first, as the
  stop condition, then only the finish steps this project adds, and last the line that each Workflow
  step was followed, checked once. A check that cannot always run says what to report instead.
- A test that pins other headings wins: keep them, and put these sections' lines under them.
