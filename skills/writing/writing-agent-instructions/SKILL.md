---
name: writing-agent-instructions
description: Use when the owner asks to write, restructure, review or trim a repository's AGENTS.md and its CLAUDE.md copy, including setting up agents for a new repository or a file grown too long. It supplies a short, stable file of six sections, a brief, the layout, the commands, the conventions, the skills and the subagents, when to change it at all, the smallest-complete-change rule, and the checks that prove the file works. Do not use for documentation written for people or for a skill's own instructions.
---

# Writing agent instructions

`AGENTS.md` is read by every agent before it knows its task, so every line costs every turn and a
long file is followed less. Write it like a short map of the project: a brief, where things are,
the commands, the conventions, the skills and the subagents. About 30 to 60 lines. It changes
rarely: a wrong path or command is fixed; the rest changes only when the owner asks.

## When to change the file

The file changes rarely. Facts are kept true; judgment changes only when the owner asks.

- **Facts: Project Layout and Commands.** A change that moves a path or changes a command fixes its
  line in the same change. A line found wrong is checked against the code, replaced, and named in
  the reply.
- **Everything else only when the owner asks to change this file.** A requirement for one task,
  "remember this", or a memory is not that: it belongs to the task or the agent's notes.
- **Replace, never append.** Fix the line that is wrong. A new convention merges into one or
  replaces one; the count does not grow.
- **Never a log:** no dates, incidents, "added after" notes or past decisions.
- **Unsure:** ask the owner with the exact line, and change nothing.

## 1. Read the repository first

1. Read [Examples](references/examples.md) and match their length and voice.
2. Read the manifests, real commands, docs, and what went wrong before. A rule the code disproves
   teaches the agent to ignore the file.
3. Search the tests and CI for the file's name. Keep any heading or order they pin.

- **Rewriting:** list every old rule and mark it keep, merge, move, fix or drop. Drop only what is
  false, derivable from the code, or said elsewhere. Report a named skill that is not installed.
- **Git standards are rules:** branch, commit and cleanup rules every commit needs stay in the file;
  a procedure only some runs need, such as releasing, moves word for word to a doc it points at.
- **One rule:** change only that rule and the line that causes the behavior.

## 2. Keep the pair identical

1. Edit `AGENTS.md`, then copy it over `CLAUDE.md`. Claude Code reads only the second.
2. Say so in one short Conventions line: "`AGENTS.md` and `CLAUDE.md` are identical."
3. Back it with a check: the repository's own, or
   `python3 <this skill's folder>/scripts/check_pair.py <repository root>`. Never write this skill's
   path into the file; the project may not have the skill.

## 3. Write the sections

[Structure](references/structure.md) has the template. Each section is a heading and one-line
bullets.

1. **Brief.** One sentence under the title: what the project is and its stack at a high level
   (languages, frameworks, storage, how the parts connect), with its audience in a few words when
   it fits. Keep stakes out: "a release reaches every user" goes in Conventions, beside its rule.
2. **Project Layout.** Entry points first, then one line per area saying what it owns. Read
   [Layout](references/layout.md) first.
3. **Commands.** One bullet per command an agent runs, in a form that leaves the tree unchanged.
   Give the fast check for one change before the full gate, with how long each takes, and mark the
   slow ones "run it in the background": an agent that waits on a long run spends the owner's time
   and money doing nothing. End with the gate: "Done when `<checks>` pass." Run each check on the
   untouched tree first: one that already fails is written "no new failures in the lines you
   change".
4. **Conventions.** The core ones, costliest first, each one line of 100 characters at most, reason
   included: the rule, its reason, the symbol to copy. Five to twelve lines, plus the working order
   and the git rules:
   - first, before the costliest rule, the working order (step 4): match the files beside the
     change, the smallest complete change, the guards, and last, new behavior gets a test seen
     failing first, and the reply names what was skipped or not checked (no example unless the
     code shows one);
   - the project's own standards: the docs for the installed version, where new code goes, the
     shape it takes, the shape of a test, and how money or errors are handled;
   - the never-rules and ask-first gates, each with its reason;
   - the doc to read before a job only some runs do, such as releasing;
   - git as this project does it, where it differs from defaults; the two files are identical;
   - the gate: "Fix a wrong path or command here; change the rest only when the owner asks, not
     for a session."

   Read [Conventions](references/conventions.md) first. Link a `CONVENTIONS.md` only when standards
   need examples or more than a line, or for workflow policy with no code a docs page could cite.
5. **Skills.** One line: "Check every skill you have, not only these, and load each one that relates
   before editing." The list names only some, so it must not read as all of them.
   Then `name`: the work as it arrives ("an error message"), for installed skills an agent would
   otherwise miss, in the project or for the user. Listing every skill loads none more.
6. **Subagents.** One line: "Check every subagent you have, not only these, and use each at the
   moment its line names." Then one line each for the installed subagents the work should use,
   as the moment and the job: "`code-reviewer`: before you commit a change, have it review the
   diff." A line naming only what it is for is read and then skipped. With none, leave it out.

A large repository may move the layout to `CODEMAP.md` and a job's steps to its own page, each with
one pointer line. Add nothing else unless the owner asks.

## 4. Keep the smallest complete change

Agents over-build and under-finish. Open Conventions with this working order, word for word but for
the guards:

> Work in this order:
>
> 1. Does the change need to exist, or does code here already do that? Match the files beside it.
> 2. Change what the task names, and each test, caller and doc that change would leave false.
> 3. Unasked limits, steps, wider access, refactors and fixes elsewhere go in the reply, not the diff.
> 4. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
> 5. Never cut <the project's guards, by name>, even to make a change smaller.
> 6. Write new behavior's test and see it fail before its code; the reply names what was skipped.

Name the project's own guards: validation at its trust boundary, its data-loss checks, security and
accessibility checks, and anything the owner asked for. Code moved or merged keeps its own. The
smallest change still includes its test and every place it makes false: never trade them for size.
Copy the order whole: its lines were measured together, so step 5's reason rule and step 7's merge
test leave it as it is.

## 5. Write each line so an agent follows it

- **Checkable:** a command, path, value or symbol.
- **Its reason, in one clause.** A bare order is applied literally and nowhere else. Never invent
  one: keep the owner's words or ask.
- **What to do instead,** when forbidding.
- **One term per thing.** A new word reads as a new thing.
- No capitals for emphasis, and bold only short labels.

## 6. Keep out

- Anything the code or its history holds: tours of every file, counts, versions, dated notes,
  incident stories, framework basics, rules a linter enforces.
- Generic advice: "write clean code", "keep functions small". A concrete rule the owner wrote, such
  as a 30-line function limit, is not generic: it stays.
- Anything only one job needs: point at its doc.
- What must happen every time with no judgment: make it a check, not a line.

## 7. Prove the file works

1. **Count it:** about 30 to 60 lines.
2. **Test each line:** would removing it cause a mistake here; which code change would make it
   false?
3. **Verify every path, command and symbol,** and search the code for every rule. One file that
   breaks a rule means the rule names that exception or goes to the owner as a question.
4. **No two rules contradict, and none overrides a workflow.** Merge two rules that overlap. Read
   each doc the file points at; a never-rule a workflow breaks names the exception: "Never commit
   to `main` except the release commit (`docs/releasing.md`)."
5. **Each fact once.** An "only X does Y" in the layout is not restated as a rule; only the guard
   line names it again. Nothing copies a doc the file points at.
6. **The pair is identical,** by its check.
7. **Watch a fresh agent.** Give it two or three typical tasks. It should find the right file within
   a few reads, load the skills the work needs, and keep the conventions.

Read [Sources](references/sources.md) when a rule here is questioned or changed.

## Traps

- **The file grows by the session.** An owner's one-off request became a convention, then another.
  The gate line keeps it out; an edit replaces a line rather than adds one.
- **The copies drift.** An edit reached one file. Copy it over and add the check.
- **The file grows back into a manual.** Bullets of three lines are a wall of text. Each stays one
  line; detail goes to a linked doc.
- **Reasons cut to fit one line.** "Never push to `release`." Keep the clause: "it deploys to every
  customer."
- **Inherited rules contradict the code.** A template copied to a fork. Rewrite or delete them.
- **A rule overrides a workflow.** "Never commit to `main`" while the release doc commits there: the
  agent obeys the rule and the release lands on a side branch. Name the exception.
- **Rules the code breaks.** "Handlers never open a connection" while one does. Search first.
