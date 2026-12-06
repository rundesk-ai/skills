# Structure

Read this when writing or restructuring a section. Each section is a heading and short bullets, one
thing per line. Adapt the wording to the repository and keep every line true of its code.
[Examples](examples.md) shows sections from maintained files.

## Opening

```markdown
# AGENTS

<What the project is.> <Who it is for, or who runs it.> <The one or two facts every rule follows
from, such as what it must never break.>
```

One paragraph of two to four sentences: the brief an agent reads before anything else. Not here: a
feature tour, the project's history, the team.

## Before you work

```markdown
## Before you work

- **Skills.** Check every skill you have by name and description, and load each one that relates,
  in one pass, before editing: an agent that has started editing has stopped loading.
- **Docs.** Read the doc for the work, from Where things are.
- **Smallest complete change.**
  - List every place it must reach: <callers, tests, fixtures, docs>.
  - Take the first option that fully works: does it need to exist; is it already here; does
    <the platform> do it; otherwise the least new code.
  - Add no abstraction, wrapper, option or "for later" code nobody asked for; touch nothing the
    task did not send you to.
  - Finish what it breaks, delete what it leaves unused, and list anything already unused for the
    owner.
  - Never cut <the repository's validation, data-loss guards and security checks, by name>, or
    anything the owner asked for; code moved or merged keeps its own.
- **Evidence.** Do not contradict the owner without it. A bug the owner reports is real; reproduce
  it before fixing it.
```

Name the repository's own guards in the last part of the smallest-change rule: `requireRole`, the
`0600` file, the lock file.

## Skills

```markdown
## Skills

Load the relevant skill when the work reaches its area:

- `<skill>`: <the work it covers, as the work arrives>.
```

List only skills installed in the repository's skills folder, about eight at most: those whose work
arrives under another name, and any that cut across the rest, such as one for any text a person
reads. With no skills installed, leave the section out.

## Workflows

```markdown
## Workflows

**<The recurring job, such as changing a route>**
1. <What to read first>: `<doc>`.
2. <What to do, with the command>.
3. <What to check before handing over>.
```

Only jobs that recur here and that agents get wrong without the order. A step names the command or
doc and does not restate it. A workflow that keeps growing becomes a docs page with a pointer row.

## Where things are

```markdown
## Where things are

| The work | Read |
|---|---|
| Finding where something lives | `CODEMAP.md` |
| Writing or reviewing code | `CONVENTIONS.md` |
| <a job only some runs do> | `<its page in the docs>` |
```

Leave out the row of a file the repository does not have. Every file named exists.

## Conventions

```markdown
## Conventions

- Read the files beside the one you change and match their patterns before adding anything new.
- <A git rule that differs from defaults: whether agents commit, the branch and commit format.>
- Nothing carries machine authorship: no agent name, generated-by footer or co-author line.
```

Code standards live in `CONVENTIONS.md`, never here.

## Hard rules

```markdown
## Hard rules

Ask the owner first:

- **<Area>.** <What needs approval.> <Why, in one clause.>
- **This file.** `CLAUDE.md` is a byte-identical copy; change both in the same commit.

Never:

- **<The repository's costliest mistake>.** <Why, in one clause.> <What to do instead.>
```

Only breaches that cost data, money, privacy or the owner's trust, each with its reason. Add a rule
the owner did not give only when the code shows the risk, and tell the owner. Generic advice is not
a hard rule.

## Commands

```markdown
## Commands

- Run tests: `<command>`
- Lint: `<command>`
- Run the app: `<command>`
```

Every command listed leaves the tree unchanged: for a script that rewrites files, give its check
form. A slow gate gets "run it in the background and keep working". When a person runs the app, add
that the owner judges the interface and the agent never claims a visual result works.

## Definition of done

```markdown
## Definition of done

Re-read this file and check each item below before calling the work done.

1. <The gates> pass, observed.
2. New behavior is proven by a test seen failing without it.
3. <The two or three rules work here most often breaks> held.
4. The docs, `CODEMAP.md` and `CONVENTIONS.md` are true, and nothing the task created is left
   behind.
5. The reply names what was skipped or not checked, and any risk.
```

## Rarer sections

- **Documentation duties:** which doc each kind of change keeps true, and where a trap an agent hits
  is written down.
- **Delegation and review:** delegate only a large, self-contained subtask, briefed with these
  rules; review scales with risk.

Each is a docs page with a pointer row once the repository has docs.
