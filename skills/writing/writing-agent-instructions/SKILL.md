---
name: writing-agent-instructions
description: Use when writing, restructuring, reviewing or trimming a repository's AGENTS.md and its CLAUDE.md copy, including setting up agents for a new repository, a rule agents keep ignoring, or a file grown too long. It supplies a short, stable file of workflows, pointers, skills and conventions, the smallest-complete-change rule, and the checks that prove the file works. Do not use for documentation written for people or for a skill's own instructions.
---

# Writing agent instructions

`AGENTS.md` is the page every agent reads before it knows its task. It is loaded into every
session, so every line is paid for on every turn, and agents follow a long file less. So the file
is light and stable: workflows, pointers, skills and conventions, most of them one line each. It
changes when the way the project works changes, never because the code did, and what only some
runs need lives in a doc the file points at.

Change the file only when asked, and show the owner the diff.

## 1. Read the models, then the repository

1. Read [Examples](references/examples.md) and match their voice and depth.
2. Read the repository: its manifests, real commands, docs, and what went wrong before. A rule the
   code disproves teaches the agent to ignore the file.
3. Search the tests and CI for the file's name. Keep any heading or order they pin, exactly.

- **Rewriting a file:** list every rule in the old one, check each against the code, and mark it
  keep, move, merge, fix or drop. Drop a rule only when it is false, derivable from the code, or
  said in substance in the new file or a doc it points at. Fix dead links. Report a skill the old
  file names that is installed nowhere.
- **Adding or changing one rule:** change only that rule and the line that causes the behavior.
- **A rule the code already breaks:** write it for new code, name the exceptions, and tell the
  owner what breaks it today.

## 2. Keep the pair identical

Claude Code reads `CLAUDE.md`; the other agent CLIs read `AGENTS.md`. `CLAUDE.md` is a
byte-identical copy.

1. Edit `AGENTS.md`, then copy it over `CLAUDE.md` in the same change.
2. State the pairing in the file: "`CLAUDE.md` is a byte-identical copy; change both in the same
   commit."
3. Back it with a check, because a written rule without one is how copies drift. Use the
   repository's own check, or add one as its own gate.
4. Run `python3 <this skill's folder>/scripts/check_pair.py <repository root>`. It prints
   `identical`, or the first line that differs with exit status 1.

## 3. Write the sections in this order

[Structure](references/structure.md) has the house wording. Omit a section with nothing specific
to say.

1. **Opening.** What the repository is, and the one or two facts everything follows from: who runs
   it, what it must never break, what a mistake costs.
2. **Before you work.** Numbered steps, in the order the agent acts:
   - Load every skill the work needs, in one pass, before editing, from a "The work | Load" table.
   - Read the doc the pointer table names for the area.
   - Read a file before editing it; search before writing new logic.
   - Make the smallest complete change (step 4).
   - Do not contradict the owner without evidence.
3. **Workflows.** Each recurring kind of work as three to seven numbered steps, each naming a
   command or a doc. An agent follows the step it is on better than a prohibition it read earlier.
   A longer workflow is a doc: link it.
4. **Where things are.** A "The work | Read" table. One row per job or area that not every run
   meets: releasing, the database, a subsystem. The first row is the code map, the doc that says
   where things live.
5. **Hard rules.** Only those whose breach costs data, money, privacy or the owner's trust. Ask-first
   gates, then never-rules, one line each with its reason. A rule one area needs lives in that
   area's doc. Where a workflow step can do a prohibition's job, write the step.
6. **Conventions.** Git, naming and style, only where they differ from defaults. Say whether agents
   commit at all, and that nothing carries machine authorship.
7. **Build, test & run.** The gate commands. Read each script first: a gate leaves the tree
   unchanged, so give the non-mutating form. A slow gate runs in the background.
8. **Definition of done.** Last, numbered, observed evidence.

For the skills table:

- List the repository's skills folder first. Every skill in the table is installed there.
- Every skill there gets the rows where its work arrives.
- A skill that cuts across the rest, such as one for any text a person reads, gets a broad row and
  joins the rows it touches. Agents skip it for one label otherwise.
- A repository that ships no skills gets no skill step.

## 4. Build in the smallest complete change

Agents over-build and under-finish. Every file carries one rule in Before you work, in five parts:

1. List every place the change must reach: callers, tests, fixtures, config, exports. Then take the
   first option that fully works: does it need to exist; is it already here; does the platform or
   an installed dependency do it; otherwise the least new code.
2. Add no abstraction, wrapper, option, config or "for later" code nobody asked for. Prefer
   deleting to adding.
3. Touch nothing the task did not send you to.
4. Be lazy about the solution, never about the change: finish what it breaks, delete what it leaves
   unused, and list anything already unused for the owner.
5. Never cut validation, data-loss guards, security, accessibility or anything the owner asked
   for. Code moved or merged keeps its own.

Keep all five. Replace each generic noun with the repository's own: its platform APIs, its trust
boundary, its data-loss guards by literal value or symbol (`0600` file, the lock file).

## 5. Write each rule so an agent follows it

- **Checkable.** Name the command, path, value or pattern: "Run `pnpm check` before claiming done".
- **One real reason, in one clause.** An agent given a bare order applies it literally and nowhere
  else. Never invent a reason: keep the owner's words or ask.
- **What to do instead,** when forbidding something.
- **From where the agent stands.** Open with what it will see: "When a migration fails on CI".
- **One term per thing.** An agent reads a new word as a new thing.
- **Label, rule, reason.** A bold label of two to five words. No capitals for emphasis.
- **Costliest mistakes first.** Add a rule only after a real mistake.

## 6. Keep out what does not need to be there

Ask of every line: does every run need it, and will it still be true after the next ten changes to
the code?

- **Both yes: it stays.** What the repository is, workflows, the two tables, the few hard rules,
  conventions, gates, done.
- **Only some runs need it: it moves** to a linked doc, with one pointer row. How to release,
  architecture in depth, database rules, long command lists, examples. Move the text as it
  stands; never invent the detail.
- **Where files and parts live: the code map,** a doc of its own. It changes with the code, and
  this file must not.
- **The code or its history holds it, or a change would make it false: it goes nowhere in the
  file.** Logs, status, dated notes, incident stories, changelogs, counts, version numbers, file
  tours, framework basics, rules a linter enforces. An agent trusts a stale line as much as a true
  one.

What must happen every time with no judgment belongs in a check, not only in prose.

## 7. Make "done" observable

- Open with "Re-read this file and check each item below before calling the work done".
- List about five items an agent can check: the named gates passed, observed; the test seen
  failing before the fix; the docs true in the same change; interface work handed to the owner with
  what to look at; nothing the task created left behind.
- Name the gates; don't repeat their commands.
- End with the report rule: the reply names what was skipped or not checked, and any risk.
- Run each gate on the untouched tree first. One that already fails is written as "no new failures
  in the lines you change", and the existing failures go to the owner. Otherwise the next agent
  fixes code it was never sent to.

## 8. Prove the file works

1. **Count it.** About 50 to 120 lines; less for a small repository. Past that, move detail to a
   doc. Never cut a rule that prevents a real mistake to make the number.
2. **Cut-test each line.** Would removing it cause a mistake here?
3. **Stability-test each line.** Which ordinary change to the code would make it false?
4. **Verify each claim and pointer.** Every path, doc and command exists. Read a script before
   listing it; run it only in a scratch copy or when it writes nothing.
5. **No contradictions,** with another line, the code or a linked doc.
6. **The pair is identical:** `scripts/check_pair.py` prints `identical`.
7. **Watch behavior.** Give an agent a realistic task in a fresh session and read what it did.

Read [Sources](references/sources.md) when a rule here is questioned or changed.

## Traps

- **The copies drift.** An edit reached one file. Copy `AGENTS.md` over `CLAUDE.md` and add the
  check.
- **The file grew into a manual.** Area detail and procedures were inlined. Move each to a doc and
  leave a pointer row.
- **The file became a log.** Dated notes and incident stories pile up. Cut them: a lesson worth
  keeping is one rule or one step.
- **Inherited rules contradict the code.** A template's rules were copied to a fork. Rewrite or
  delete each one the stack disproves.
- **The smallest-change rule lost a part.** Callers left broken, orphans, wrappers called "the
  least new code". Keep all five parts in one rule.
- **House lines where they do not apply.** A skills step in a repository with no skills. Keep a
  line only when this repository gives it something to say.
