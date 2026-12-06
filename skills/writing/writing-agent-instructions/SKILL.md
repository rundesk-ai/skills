---
name: writing-agent-instructions
description: Use when writing, restructuring, reviewing or trimming a repository's AGENTS.md and its CLAUDE.md copy, including setting up agents for a new repository, a rule agents keep ignoring, or a file grown too long. It supplies a short, stable file of workflows, pointers, skills and conventions, the smallest-complete-change rule, and the checks that prove the file works. Do not use for documentation written for people or for a skill's own instructions.
---

# Writing agent instructions

`AGENTS.md` is read by every agent before it knows its task, so every line costs every turn and a
long file is followed less. It holds steps, pointers and the few rules every run needs, and changes
only when the way the project works does. Everything else lives in the files it points at.

- Change the file only when asked, and show the owner the diff.

## 1. Read the models, then the repository

1. Read [Examples](references/examples.md) and match their voice and depth.
2. Read the manifests, real commands, docs, and what went wrong before. A rule the code disproves
   teaches the agent to ignore the file.
3. Search the tests and CI for the file's name. Keep any heading or order they pin.

- **Rewriting:** list every old rule and mark it keep, move, merge, fix or drop. Drop only what is
  false, derivable from the code, or said elsewhere. Report a named skill that is not installed.
- **One rule:** change only that rule and the line that causes the behavior.
- **A rule the code breaks:** write it for new code, name the exceptions, and tell the owner.

## 2. Keep the pair identical

1. Edit `AGENTS.md`, then copy it over `CLAUDE.md` in the same change. Claude Code reads only the
   second.
2. Say so in the file: "`CLAUDE.md` is a byte-identical copy; change both in the same commit."
3. Back it with a check, since a rule without one is how copies drift: the repository's own, or
   `python3 <this skill's folder>/scripts/check_pair.py <repository root>`.

## 3. Write the sections in this order

### The house layout

Every repository uses the same files, so an agent that knows one knows them all.

| File | Holds | Changes when |
|---|---|---|
| `AGENTS.md` | steps, pointers, the few hard rules | the way of working changes |
| `CODEMAP.md` | where things live: entry points, areas, boundaries | an area moves |
| `CONVENTIONS.md` | the standards code here keeps, with reasons | a standard changes |
| a page in the docs | one job only some runs do: releasing, migrations | the job changes |

- Create a file only when there is something to put in it.
- Use these names, at the root, unless a test or tool pins another.
- Open each file with one line saying when to read it.
- Say a thing in one file only, or the copies drift.
- Read [Code map](references/codemap.md) before writing `CODEMAP.md` and
  [Conventions](references/conventions.md) before `CONVENTIONS.md`.

### The sections of `AGENTS.md`

Each section is a heading and short bullets, one thing per line. [Structure](references/structure.md)
has the house wording. Write a section only when this repository gives it something to say.

1. **Opening.** One paragraph of two to four sentences, a quick brief: what the project is, who it
   is for, and the one or two facts every rule follows from.
2. **Before you work.** Load every skill that relates; read the doc for the work; make the smallest
   complete change (step 4); do not contradict the owner without evidence.
3. **Skills.** `name`: the work it covers, for each installed skill an agent would otherwise miss,
   about eight at most. The agent still checks every skill it has; with none installed, no section.
4. **Workflows.** A job that recurs here and goes wrong without its order, as three to seven
   numbered steps, each naming a command or doc.
5. **Where things are.** A "The work | Read" table: `CODEMAP.md`, `CONVENTIONS.md`, then job pages.
6. **Conventions.** Match the files beside the one you change; git rules that differ from defaults;
   no machine authorship. Code standards live in `CONVENTIONS.md`.
7. **Hard rules.** Only breaches that cost data, money, privacy or trust. Ask-first gates, then
   never-rules, one line each with its reason.
8. **Commands.** One bullet per gate, in a form that leaves the tree unchanged.
9. **Definition of done.** Last (step 7).

## 4. Build in the smallest complete change

Agents over-build and under-finish. Every file carries this rule in Before you work, all five parts:

1. List every place the change must reach: callers, tests, fixtures, config, exports. Take the
   first option that fully works: does it need to exist; is it already here; does the platform or
   an installed dependency do it; otherwise the least new code.
2. Add no abstraction, wrapper, option, config or "for later" code nobody asked for. Prefer
   deleting to adding.
3. Touch nothing the task did not send you to.
4. Be lazy about the solution, never about the change: finish what it breaks, delete what it leaves
   unused, and list anything already unused for the owner.
5. Never cut validation, data-loss guards, security, accessibility or anything the owner asked
   for. Code moved or merged keeps its own.

Name the repository's own platform APIs, trust boundary and data-loss guards (`0600` file, the
lock file) in place of the generic nouns.

## 5. Write each rule so an agent follows it

- **Checkable:** a command, path, value or pattern. "Run `pnpm check` before claiming done."
- **One real reason, in one clause.** A bare order is applied literally and nowhere else. Never
  invent one: keep the owner's words or ask.
- **What to do instead,** when forbidding.
- **From where the agent stands:** "When a migration fails on CI".
- **One term per thing.** A new word reads as a new thing.
- **A bold label of two to five words.** No capitals for emphasis.

## 6. Keep out what does not need to be there

Ask of every line: does every run need it, and will it survive the next ten changes to the code?

- **Both yes:** it stays.
- **Some runs need it:** move it as it stands to its file in the house layout, with one pointer
  row. Never drop a rule that prevents a real mistake.
- **The code or history holds it, or a change would make it false:** cut it. Logs, status, dated
  notes, incident stories, counts, versions, file tours, framework basics, linted rules.
- **It must happen every time with no judgment:** it needs a check, not only prose.

## 7. Make "done" observable

- Open with "Re-read this file and check each item below before calling the work done".
- About five checkable items: the named gates passed, observed; the test seen failing before the
  fix; the docs true in the same change; interface work handed to the owner; nothing left behind.
- End with: the reply names what was skipped or not checked, and any risk.
- Run each gate on the untouched tree first. One that already fails becomes "no new failures in
  the lines you change", and the owner hears what fails.

## 8. Prove the file works

1. **Count it:** about 40 to 100 lines. Past that, trim the skills list and hard rules first.
2. **Test each line:** would removing it cause a mistake; which code change would make it false?
3. **Verify every path, doc and command.** Read a script before listing it.
4. **Each rule once, each with its reason.** Search the files it points at for every rule; one said
   twice drifts, and one without its reason is applied literally.
5. **The pair is identical,** by its check.
6. **Watch a fresh agent.** Give it two or three typical tasks. It should open the right file within
   a few reads, load the skills the work needs, and follow the rules. A detour names the pointer or
   line to fix.

Read [Sources](references/sources.md) when a rule here is questioned or changed.

## Traps

- **The copies drift.** An edit reached one file. Copy it over and add the check.
- **A manual or a log.** Area detail, a long skills list, dated notes. Move detail out; a lesson
  worth keeping is one rule or one step.
- **Reasons cut to fit one line.** "Never run `db:reset`." Keep the clause: "it wipes the shared
  staging database."
- **Inherited rules contradict the code.** A template copied to a fork. Rewrite or delete them.
- **The smallest-change rule lost a part.** Broken callers, orphans, wrappers. Keep all five.
- **House lines that do not apply.** A delegation section in a one-person tool, an empty
  `CONVENTIONS.md`. Keep only what this repository needs.
