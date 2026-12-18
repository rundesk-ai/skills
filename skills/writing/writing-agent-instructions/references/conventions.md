# Conventions

Read this before writing the standards in the Conventions section: how this project's code is written, so
the next agent writes code that looks like the code around it. Consistency with the code
here beats any outside style guide.

## Find the standards

The code is the evidence; the owner is the authority.

1. **Configuration:** linter, formatter, type checker, CI. A tool's rules need only its command.
2. **What repeats:** read two or three files per area. What all of them do the same way is a
   standard: money, errors, which module alone does a job, test setup. One file's habit is not.
3. **What is already written:** docs, comments that state a rule, the pull-request template.
4. **History, when there is some:** `git log` on core files and review comments. A correction made
   twice is a standard.
5. **The owner:** ask about anything inferred, and wherever the code disagrees with itself.

Look for these five in every project; write a line only for each the project has:

- **The docs for the installed version,** and the near-miss to not guess from: a similar framework
  or an older version. Agents write code for the wrong API when the file is silent.
- **Where new code goes:** which folder, and what lives together.
- **The shape new code takes:** the pattern a handler, component or job follows, and where code
  that does not fit goes instead.
- **Comments:** only for a non-obvious why, when the code shows that habit.
- **The shape of a test:** its kind, the fakes, where it goes; a real test, never a throwaway
  script, and never a test of the framework. Say which work gets unit tests with no database
  (rules, parsing, formatting) and which gets database tests (routes, commands, queries), when
  the project does both.

## Write each one

- **One line, about 100 characters at most: rule, then reason.** "Times are UTC in storage, local
  only in `alert.Render`: a local time stored once shifts every alert."
- **Name the symbol that does it right.** It is what an agent copies.
- **Costliest first.**
- **Five to twelve lines,** plus the working order and the git rules every commit needs. Keep the
  ones an agent would get wrong without being told.

Move them to `CONVENTIONS.md`, with one pointer line, only when they need what a line cannot hold:
a bad-and-good example, or more than about twelve standards. There, group them by area and keep the
same one-line form, with a short example under the rule that is misread without one.

## Keep out

- What a linter or formatter enforces: the command is in Commands.
- Generic advice and language basics.
- A format another doc owns: point at the doc.
- A rule the code does not follow and the owner did not confirm.

## Check

- Search for each rule across the code before keeping it. One file that breaks it means the rule
  names that exception or goes to the owner as a question; never state it as the standard.
- Every symbol and path exists.
- No convention repeats a fact the layout already states.
- No two rules contradict, and none contradicts a doc the file points at. Merge two rules that
  overlap into one line.
