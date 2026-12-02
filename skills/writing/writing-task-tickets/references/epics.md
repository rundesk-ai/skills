# Epics and milestones

An epic is a milestone on the roadmap: one focus the team works toward, with the stories and tasks
that reach it filed under it. Its job is to show why the team is doing the work and what it is
worth to the business compared with what it has today, so the owner and every team can see
whether it is worth the investment and weigh it against the rest of the roadmap. A reader
scanning the board should see the roadmap in the epic titles alone, in order. An epic written like
a task (a component, a step, a part of the plan) says what gets built but not why, and the real
tasks end up with no milestone to sit under.

## The shape

```markdown
**Title:** [M<n>] <the focus in two or three words>

**Objective:** <One sentence: what will be true once this milestone is reached.>

**Value:** <Two or three sentences that sell it: what the company will get, why that matters
against what it has today, and what it is worth.>

**Done when**
- <How the team will check that the objective was met and the value arrived>
```

- **Title** names the focus in two or three words, because it is read in a row with the others:
  "[M1] Foundation", "[M3] Partner billing". The number goes first so the board sorts and reads as
  the roadmap; use the team's own prefix when it has one. A sentence in the title makes it a task.
- **Objective** is one sentence saying what will be true once the milestone is reached: "Every
  partner will be billed from the platform instead of a spreadsheet." It is the goal, not the work:
  "Build the billing export, migrate partners and retire the spreadsheet" lists tasks. The
  milestone has not happened yet, so write "will" and "can", never as if it already had. The
  Objective replaces the user story and the Problem: a milestone serves many people, and a story
  picks one.
- **Value** is the sell: the convincing case for why the company is doing this, written for the
  owner and the teams who decide whether it is worth the investment. Lead with what the company
  will get, and who gets it; then show why that matters against what the
  business has or does today (from its current systems, the plan or what the person said); then
  what it is worth in money, time, risk or customers, and the company goal it moves forward when
  one is written down or was said. Two or three sentences: "Finance will send every partner's
  invoice on the first in under an hour. Today it takes two days of spreadsheet work a month and
  errors still reach partners, so this saves about 24 days a year and gets us closer to running
  every partner from one platform." Start with the gain itself: Value already describes the
  finished milestone, so "Once this is done" or "When this ships" only delays it. A reader who stops
  after the first sentence should already know why this is worth doing. Keep it to three
  sentences at most; a fourth usually repeats the third. Value comes only from what you were told
  or can read: never invent a figure or a goal, never work out a new one from a given figure ("three
  days at each close" is not "36 days a year" unless the person says so), and never leave a
  bracketed gap in its place: ask first (see
  [Ask before writing the value](#ask-before-writing-the-value)).
- **Done when** is how the team will check that the objective was met and the value arrived: two to
  five results someone can check, each one that passes or fails. "Every partner's invoice for the
  month goes out from the platform on the first" and "finance spends under an hour on billing that
  month" validate the milestone; "the invoice template is built" is a task under it, and "all
  stories are closed" proves only that work happened. The rules in [Requirements](requirements.md)
  hold, at this level.
- **Children** are tracker links. Never list the stories or tasks in the body: the list goes stale
  the day one is added.

Write every part as a person would say it: "operations will be able to change routing in
minutes", not "operations changes routing in minutes".

## Ask before writing the value

A placeholder such as "[value?]" hands the gap back to the reader and goes into the tracker as it
is. When what you were given and what you can read (the plan, the company's goals, its current
systems) do not say, for a milestone, what the business has or does today, what the gain is worth,
or which company goal it serves, ask before drafting, and stop. Give only the questions, grouped by
milestone, with at most a one-line lead-in: the fewest that would let you write every Value, each
answerable in a line. "Today, how long do the account managers spend answering partners who ask for
their numbers?" "Is there a company goal this year that partner reporting serves?" Never put an
example or guessed answer inside a question, and never assume one: the point is to learn what is
true. Draft once they answer. When they tell you to go ahead without, write each Value from what is
known, and say in a note, not in the epic, what is still missing.

## Detail follows what the team knows

Write the milestone being worked on in full. Every later milestone gets its title, Objective and
Value, because the roadmap's order and the investment in it rest on them; a short Value built on
what the person told you beats none. Add Done when once a milestone becomes the one being worked on: a guessed list
for work not yet started is read as a commitment, and nobody remembers to correct it. When work on
a milestone turns up an unknown, change the epic then.

## Scoping a roadmap

- **One focus per milestone.** An Objective that needs "and" to join two goals is two milestones,
  or one of them is a story.
- **Each one reached on its own.** Once its Done when passes, something works that did not before.
  A milestone that only finishes when the next one does merges with it.
- **Order by dependency, then value.** What later milestones build on comes first; the number shows
  the order.
- **Few enough to read at a glance.** A roadmap of many small milestones is a task list. A
  milestone whose work fits in one story is a story under its neighbor.
- **A theme is not an epic.** A theme or initiative, such as "partner self-service", can run
  across several milestones, so it sits a level above them: a label on the epics, or the tracker's
  parent level when it has one. Each epic's Objective is that one milestone's step toward the theme.
  Some trackers put a milestone above epics; follow the tracker's own levels, and keep the focus
  where the milestone lives.

## Reviewing epics

Check each epic against the shape, then the set against the scoping rules. The usual faults:

| Fault | Fix |
|---|---|
| The epic is task-sized: one part, one component or one step of a plan | Make it a story or task under the milestone it serves |
| The title is a sentence or a technical name | The focus in two or three words, numbered |
| The body lists steps, stories or a design | Keep the Objective, Value and Done when; the work belongs in the children |
| The Objective says what gets built but not why | Restate it as what will be true, and put the why in Value |
| The value is missing, a bracketed gap, or only a "so" clause | Write Value as the sell: what the company will get, why it matters against today, and what it is worth, asking for what you do not know |
| Value says "the business benefits" | Name each team that gains and what it will be able to do |
| Done when lines are tasks ("the export is built") or "all stories closed" | Restate each as the check that the value arrived, or move it to a story |
| A distant milestone carries a detailed plan | Cut it to the title, Objective and Value until it is the one being worked on |

Propose the corrected set with one line per change saying why; the person decides, and the tracker
change is theirs to approve.
