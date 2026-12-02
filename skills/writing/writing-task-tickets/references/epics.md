# Epics and milestones

An epic is a milestone on the roadmap: one focus the team works toward, with the stories and tasks
that reach it filed under it. Its job is to show why the team is doing the work and what it is
worth to the business, so anyone reading it can weigh it against the rest of the roadmap. A reader
scanning the board should see the roadmap in the epic titles alone, in order. An epic written like
a task (a component, a step, a part of the plan) says what gets built but not why, and the real
tasks end up with no milestone to sit under.

## The shape

```markdown
**Title:** [M<n>] <the focus in two or three words>

**Focus:** <What will be true once this milestone is reached, and the value it brings the business.>

**Done when**
- <How the team validates that the milestone delivered that value>
```

- **Title** is short, because it is read in a row with the others: "[M1] Foundation", "[M3] Partner
  billing". The number goes first so the board sorts and reads as the roadmap; use the team's own
  prefix when it has one. A sentence in the title makes it a task.
- **Focus** says why, in one or two sentences: what will be true once the milestone is reached,
  then what it is worth in money, time, risk or customers. "Every partner will be billed from the
  platform, so invoices can go out on the first without two days of spreadsheet work, and billing
  errors will stop reaching partners." The milestone has not happened yet, so write it with "will"
  and "can", never as if it already had. Not the work:
  "Build the billing export, migrate partners and retire the spreadsheet" says what, never why.
  Write it as you would say it: "operations will be able to change routing in minutes", not
  "operations changes routing in minutes". Use a real figure when one is known; never invent one, write
  "[value?]" and ask. The Focus replaces the user story and the Problem: a milestone serves many
  users, and a story picks one.
- **Done when** is how the team validates that the value arrived: two to five results someone can
  check, each one that passes or fails. "Every partner's invoice for the month goes out from the
  platform on the first" validates the milestone; "the invoice template is built" is a task under
  it, and "all stories are closed" proves only that work happened. The rules in
  [Requirements](requirements.md) hold, at this level.
- **Children** are tracker links. Never list the stories or tasks in the body: the list goes stale
  the day one is added.

## Detail follows what the team knows

Write the milestone being worked on in full. Give every later milestone a title and a Focus only,
and add Done when once it becomes the one being worked on: a guessed list for work not yet started
is read as a commitment, and nobody remembers to correct it. When work on a milestone turns up an unknown, change
the epic then.

## Scoping a roadmap

- **One focus per milestone.** A Focus that needs "and" to join two goals is two milestones, or one
  of them is a story.
- **Each one reached on its own.** Once its Done when passes, something works that did not before.
  A milestone that only finishes when the next one does merges with it.
- **Order by dependency, then value.** What later milestones build on comes first; the number shows
  the order.
- **Few enough to read at a glance.** A roadmap of many small milestones is a task list. A
  milestone whose work fits in one story is a story under its neighbor.
- **A theme is not an epic.** A theme or initiative, such as "partner self-service", can run
  across several milestones, so it sits a level above them: a label on the epics, or the tracker's
  parent level when it has one. Each epic's focus is that one milestone's step toward the theme.
  Some trackers put a milestone above epics; follow the tracker's own levels, and keep the focus
  where the milestone lives.

## Reviewing epics

Check each epic against the shape, then the set against the scoping rules. The usual faults:

| Fault | Fix |
|---|---|
| The epic is task-sized: one part, one component or one step of a plan | Make it a story or task under the milestone it serves |
| The title is a sentence or a technical name | The focus in two or three words, numbered |
| The body lists steps, stories or a design | Keep the Focus and Done when; the work belongs in the children |
| The Focus says what gets built but not why | Add what it is worth to the business, or "[value?]" and ask |
| Done when lines are tasks ("the export is built") or "all stories closed" | Restate each as the check that the value arrived, or move it to a story |
| A distant milestone carries a detailed plan | Cut it to the Focus until it comes next |

Propose the corrected set with one line per change saying why; the person decides, and the tracker
change is theirs to approve.
