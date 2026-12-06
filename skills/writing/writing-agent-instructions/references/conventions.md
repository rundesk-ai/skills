# Conventions

Read this before writing or reviewing `CONVENTIONS.md`. It records the standards this project's
code keeps, so the next agent writes code that looks like the code around it. Consistency with the
code here beats any outside style guide.

## Find the standards

The code is the evidence; the owner is the authority.

1. **Configuration:** linter, formatter, type checker, CI. A tool's rules need only its command.
2. **What repeats:** read two or three files per area. What all of them do the same way is a
   standard: errors, money, time, which module alone does a job, test setup, names. One file's habit
   is not.
3. **What is already written:** docs, comments that state a rule, the pull-request template.
4. **History, when there is some:** `git log` on core files and review comments. A correction made
   twice is a standard.
5. **The owner:** ask about anything inferred, and wherever the code disagrees with itself. Write a
   disputed rule for new code and name the exceptions.

## Write each one

```markdown
# Conventions

Read this before writing or reviewing code here. `<lint command>` enforces formatting; these are
the standards it cannot check.

## <Area: money, errors, data, tests, naming>

- **<Label>.** <Rule.> <Reason, in one clause.>
```

- **Rule, then reason.** The reason lets an agent apply the rule to an unwritten case. Never invent
  one.
- **Name the symbol that does it right:** `formatAmount` in `src/money.js`. It is what an agent
  copies.
- **A bad-and-good pair only where the rule is misread without one:**

  ```js
  // bad: float euros, formatted on the spot
  const amount = (cents / 100).toFixed(2);
  // good: integer cents, formatted in the one place that does it
  const amount = formatAmount(cents);
  ```

- **Group by area** and put the costliest rule first in each.

## Keep out

- What a linter or formatter enforces: name the command once.
- Generic advice: "keep functions small", "write tests", "use clear names".
- Language and framework basics.
- Where files live (`CODEMAP.md`), how a job is done (its docs page), a format another doc owns.
- A rule the code does not follow and the owner did not confirm.

## Check

- Search for each rule across the code before keeping it. One file that breaks it means the rule
  names that exception or goes to the owner as a question; never state it as the standard.
- Every symbol and path exists.
- Nothing here is also in `AGENTS.md` or another doc.
