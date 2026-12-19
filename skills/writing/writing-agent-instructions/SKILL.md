---
name: writing-agent-instructions
description: Use when the owner asks to write, restructure, review or trim a repository's AGENTS.md and its CLAUDE.md copy, including setting up agents for a new repository or a file grown too long. It supplies a short, stable file of six sections, a brief, the layout, the commands, the workflow, the rules and when work is done, when to change it at all, the smallest-complete-change rule, and the checks that prove the file works. Do not use for documentation written for people or for a skill's own instructions.
---

# Writing agent instructions

`AGENTS.md` is read by every agent before it knows its task, so every line costs every turn and a
long file is followed less. Write it like a short map of the project: a brief, where things are,
the commands, the order of work, the rules, and when it is done. About 40 to 80 lines. It changes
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
3. Search the tests, CI and docs for the file's name and for links into its headings
   (`AGENTS.md#`). Keep any heading or order they pin.

- **Rewriting:** list every old rule and mark it keep, merge, move, fix or drop. Drop only what is
  false, derivable from the code, or said elsewhere. Report a named skill that is not installed.
- **Git standards are rules:** branch, commit and cleanup rules every commit needs stay in the file;
  a procedure only some runs need, such as releasing, moves word for word to a doc it points at.
- **One rule:** change only that rule and the line that causes the behavior.

## 2. Keep the pair identical

1. Edit `AGENTS.md`, then copy it over `CLAUDE.md`. Claude Code reads only the second.
2. Say so in one short Rules line: "`AGENTS.md` and `CLAUDE.md` are identical."
3. Back it with a check: the repository's own, or
   `python3 <this skill's folder>/scripts/check_pair.py <repository root>`. Never write this skill's
   path into the file; the project may not have the skill.

## 3. Write the sections

[Structure](references/structure.md) has the template. Each section is a heading and one-line
bullets or numbered steps.

1. **Brief.** One sentence under the title: what the project is and its stack at a high level
   (languages, frameworks, storage, how the parts connect), with its audience in a few words when
   it fits. Keep stakes out: "a release reaches every user" goes in Rules, beside its rule.
2. **Project Layout.** Entry points first, then one line per area saying what it owns. Read
   [Layout](references/layout.md) first.
3. **Commands.** One bullet per command an agent runs, in a form that leaves the tree unchanged.
   Give the fast check for one change before the full gate, with how long each takes, and mark the
   slow ones "run it in the background": an agent that waits on a long run spends the owner's time
   and money doing nothing. Run each check on the untouched tree first: one that already fails is
   written "no new failures in the lines you change".
4. **Workflow.** The working order in section 4 below, numbered, with this project's guards,
   reviewer and checks filled in. A step its filled-in names make long may wrap onto a second line.
5. **Rules.** The core ones, costliest first, each one line of 100 characters at most, reason
   included: the rule, its reason, the symbol to copy. Five to twelve lines, plus the git rules:
   - the project's own standards: the docs for the installed version, where new code goes, the
     shape it takes, the shape of a test, and how money or errors are handled;
   - the never-rules and ask-first gates, each with its reason;
   - the doc to read before a job only some runs do, such as releasing;
   - git as this project does it, where it differs from defaults;
   - the two files are identical;
   - the gate: "Fix a wrong path or command here; change the rest only when the owner asks, not
     for a session."

   Read [Conventions](references/conventions.md) first. Link a `CONVENTIONS.md` only when standards
   need examples or more than a line, or for workflow policy with no code a docs page could cite.
6. **Done when.** Last, because it is where the work ends: three to six lines an agent checks before
   it reports, so it stops when they hold and not before: the full gate passes on the final tree, or
   each gate when there are several; each finish step only this project has, such as a docs page, a
   migration check or a benchmark; and finish with "Each Workflow step was followed, checked once;
   the reply names any skipped, and why." That line sends the agent back through Workflow one time
   before it reports, not into another round of work. The gate line is the stop condition; no other
   line restates a Workflow step. Each line is one the agent can finish in this run; a check it
   cannot always run says what to report instead, so the list can always be met.

Skills and subagents live inside Workflow, not in sections of their own, because a step says when
to use them:

- **Step 2 lists every core skill,** installed in the project or for the user, one sub-bullet each,
  phrased as the work arrives (`<language-skill>`: any code in `<folder>/`). First every skill for
  the stack the brief names, each language, framework and data store, then each skill for other work
  the project does regularly: tests, docs, releases, interface design. One for any text a person
  reads gets a line as broad as that work. A skill the project never uses gets no line.
- **Step 9 lists every subagent the work should use,** reviewers and any other: one sub-bullet each,
  as the moment and the job (`code-reviewer`: a code diff, before you commit), with any policy the
  project has for it, such as which diffs always get it.
- **Each list ends by sending the agent past it:** check every other skill, or subagent, you have
  and use each one that relates. A list read as complete hides the rest.

A large repository may move the layout to `CODEMAP.md` and a job's steps to its own page, each with
one pointer line. Add nothing else unless the owner asks.

## 4. Keep the smallest complete change

Agents over-build and under-finish, and without an order they check and recheck instead of
finishing. Write Workflow as this order, word for word but for the angle brackets:

> 1. Does the change need to exist, or does code here already do that? Match the files beside it.
> 2. Load every skill that fits the work before editing: the skills below, then check every other
>    skill you have and load each one that relates.
>    - `<skill>`: <the work it covers, as the work arrives>.
> 3. Change what the task names, and each test, caller and doc that change would leave false.
> 4. Unasked limits, steps, wider access, refactors and fixes elsewhere go in the reply, not the diff.
> 5. Build only what is needed, as plainly as it works: no abstraction or option it doesn't need.
> 6. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
> 7. Never cut <the project's guards, by name>, even to make a change smaller.
> 8. Write new behavior's test and see it fail before its code.
> 9. Use the subagents below where they fit: have the one for the change review the diff once, and
>    fix what is in scope; check every other subagent you have and use each one that fits.
>    - `<subagent>`: <the moment and the job>.
> 10. Run <the fast check> while working and <the full gate> once, at the end.

Leave out step 9 when no review subagent is installed, and renumber; where one reviews code and
another prose, name each with its kind of change. Name the project's own guards: validation at its
trust boundary, its data-loss checks, security and accessibility checks, and anything the owner
asked for. Code moved or merged keeps its own. The smallest change still includes its test and every
place it makes false: never trade them for size. Copy the order whole. It is exempt from section 5's
reason rule and section 7's merge test: steps 1, 3, 4, 6, 7 and 8 were measured together, and steps
2, 5, 9 and 10 were added after.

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

1. **Count it:** about 40 to 80 lines. The skill and subagent lists may take it past that: trim
   lines that change nothing an agent does, never a core skill, a never-rule, a gate, or a command
   Done when needs.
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
   a few reads, load the skills the work needs, keep the rules, and stop when Done when holds.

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
