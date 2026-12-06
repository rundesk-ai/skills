---
name: writing-agent-instructions
description: Use when writing, restructuring, reviewing or trimming a repository's AGENTS.md and its CLAUDE.md copy, including setting up agents for a new repository, a rule agents keep ignoring, or a file grown too long. It supplies a short, stable file of workflows, pointers, skills and conventions, the smallest-complete-change rule, and the checks that prove the file works. Do not use for documentation written for people or for a skill's own instructions.
---

# Writing agent instructions

`AGENTS.md` is read by every agent before it knows its task, so every line costs every turn and a
long file is followed less. Write it like a short map of the project: a brief, where things are,
the commands, the core conventions, and the skills. About 30 to 60 lines.

- Change the file only when asked, and show the owner the diff.

## 1. Read the repository first

1. Read [Examples](references/examples.md) and match their length and voice.
2. Read the manifests, real commands, docs, and what went wrong before. A rule the code disproves
   teaches the agent to ignore the file.
3. Search the tests and CI for the file's name. Keep any heading or order they pin.

- **Rewriting:** list every old rule and mark it keep, merge, move, fix or drop. Drop only what is
  false, derivable from the code, or said elsewhere. Report a named skill that is not installed.
- **One rule:** change only that rule and the line that causes the behavior.

## 2. Keep the pair identical

1. Edit `AGENTS.md`, then copy it over `CLAUDE.md`. Claude Code reads only the second.
2. Say so in one Conventions line: "`CLAUDE.md` is a byte-identical copy; change both together."
3. Back it with a check: the repository's own, or
   `python3 <this skill's folder>/scripts/check_pair.py <repository root>`. Never write this skill's
   path into the file; the project may not have the skill.

## 3. Write five sections

[Structure](references/structure.md) has the template. Each section is a heading and one-line
bullets.

1. **Brief.** Two to four sentences under the title, a high-level overview: what the project is,
   its core audience and what it is designed to do for them, and the one or two facts every rule
   follows from. An agent reads it to know what the work is for.
2. **Project Layout.** Entry points first, then one line per area saying what it owns. Read
   [Layout](references/layout.md) first.
3. **Commands.** One bullet per command an agent runs, in a form that leaves the tree unchanged.
4. **Conventions.** The core ones, costliest first, each one line of about 100 characters at most:
   the rule, its reason, the symbol to copy. Five to twelve lines:
   - match the files beside the one you change;
   - make the smallest complete change (step 4);
   - the project's own standards, such as how money or errors are handled;
   - the never-rules and ask-first gates, each with its reason;
   - the doc to read before a job only some runs do, such as releasing;
   - new behavior gets a test seen failing first, and the reply names what was skipped or not
     checked;
   - git, and the identical `CLAUDE.md`.

   Read [Conventions](references/conventions.md) first. Link a `CONVENTIONS.md` only when standards
   need examples or more than a line to explain.
5. **Skills.** One line: check every skill you have and load each that relates before editing.
   Then `name`: the work it covers, for the installed skills an agent would otherwise miss. With
   none installed, leave the section out.

A large repository may move the layout to `CODEMAP.md` and a job's steps to its own page, each with
one pointer line. Add nothing else unless the owner asks.

## 4. Keep the smallest complete change

Agents over-build and under-finish. One Conventions line carries the rule:

> Make the smallest complete change: finish every place it reaches; never cut <guards, by name>.

Name the project's own guards: validation at its trust boundary, its data-loss checks, security and
accessibility checks, and anything the owner asked for. Code moved or merged keeps its own.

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
4. **Each rule once, with its reason.**
5. **The pair is identical,** by its check.
6. **Watch a fresh agent.** Give it two or three typical tasks. It should find the right file within
   a few reads, load the skills the work needs, and keep the conventions.

Read [Sources](references/sources.md) when a rule here is questioned or changed.

## Traps

- **The copies drift.** An edit reached one file. Copy it over and add the check.
- **The file grows back into a manual.** Bullets of three lines are a wall of text. Each stays one
  line; detail goes to a linked doc.
- **Reasons cut to fit one line.** "Never push to `release`." Keep the clause: "it deploys to every
  customer."
- **Inherited rules contradict the code.** A template copied to a fork. Rewrite or delete them.
- **Rules the code breaks.** "Handlers never open a connection" while one does. Search first.
