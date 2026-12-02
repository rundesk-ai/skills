# Epics and milestones

An epic is a milestone on the roadmap: one big focus the team works toward, with the stories and
tasks that reach it filed under it. Its job is to show why the team is doing the work and what the
team gets from it compared with what it has today, so anyone deciding can see whether it is worth
the investment and weigh it against the rest of the roadmap. A reader scanning the board should see
the roadmap in the epic titles alone, in order. An epic written like a task (a component, a step, a
part of the plan) says what gets built but not why, and the real tasks end up with no milestone to
sit under.

## Before writing a word

1. **Test the set.** List every milestone first, inherited ones included: a phase in a plan is not
   automatically an epic. For each, ask whether it is a big, separate outcome the business would
   name on its own. A milestone whose work fits in one story is a story under its neighbor. When two
   Objectives could swap their Business Values, they are one milestone. Fold the small ones yourself, with one
   line in the notes saying why, before asking anything or polishing any wording: a question about
   a milestone that should not exist wastes the person's time, and so does good wording on one. A
   folded piece whose purpose you cannot tell goes in the notes as a story to place, not as a
   question that holds up the rest.
2. **Get each focus in the person's own words.** For a roadmap, ask the person who owns it to say
   each milestone's focus in one line, the way they would say it out loud ("Foundation is to prove
   the system can work and scale"). Build the Objective from that line's meaning, not its exact
   words: the rules below still hold, so "follow up with every lead without ever messaging someone
   who opted out" becomes what we will do and what the system will check. A plan's pages are
   more precise and less true to how the people running the work think about it.
3. **Ask only about what remains.** When a milestone left after folding has nothing in what you
   were given to build its Business Value from, ask (see
   [Ask before writing the value](#ask-before-writing-the-value)). When every remaining milestone
   has a focus line or facts to work from, write the set now; partial facts are enough.

## The shape

```markdown
**Title:** [M<n>] <the focus in two or three words>

**Objective:** <One sentence: what will be true once this milestone is reached.>

**Business Value:**
<One short paragraph per gain: what we gain, then what we have today instead. Two or three
sentences each, and at most three paragraphs.>

**Done when**
- <How the team will check that the objective was met and the value arrived>
```

- **Title** names the focus in two or three words, because it is read in a row with the others:
  "[M1] Foundation", "[M3] Partner billing". The number goes first so the board sorts and reads as
  the roadmap; use the team's own prefix when it has one. A sentence in the title makes it a task.
- **Objective** is one sentence saying what will be true once the milestone is reached: "Finance
  will bill every partner from the platform instead of a spreadsheet." It is the goal, not the work:
  "Build the billing export, migrate partners and retire the spreadsheet" lists tasks. The
  milestone has not happened yet, so write "will" and "can", never as if it already had. The
  Objective replaces the user story and the Problem: a milestone serves many people, and a story
  picks one.
- **Objective and Business Value do different jobs.** The Objective says what we're doing: what
  will be true once the milestone is reached. Business Value says why: what the company gets from
  it that the business can see or realize, in money, time, risk, customers or decisions it can
  now make. A Value sentence that describes what we'll build, how it works or how we'll get there
  ("the old system forwards every lead to the new one") belongs in the Objective or in a ticket,
  not here. A capability is value only when the sentence says what it gets the company: "we can
  add routing rules on a lead's state" is what; "more leads go to the partner most likely to buy
  them" is why. Ask of each Value sentence: so what, for the company? If the answer isn't in the
  sentence, it isn't value yet.
- **Business Value** is what the business gains, and the case for doing the work. Each gain gets
  its own short paragraph: lead with what we will get, then what we have or do today instead, then
  what it is worth in money, time, risk or customers. "Finance will send every partner's invoice on
  the first in under an hour. Today it takes them two days of spreadsheet work a month, and errors
  still reach partners." A milestone with one gain has one paragraph; one with several gives each
  its own, two or three sentences each and at most three, so a reader can take them one at a time.
  Keep each gain's "today" beside it: a closing paragraph of everything that's wrong today leaves
  the reader matching pains to gains themselves. One paragraph doing four jobs, the record, the
  bridge, routing and today's systems, is a wall nobody reads. More than three gains usually means
  two milestones. Start with the gain itself: Business Value already describes the finished
  milestone, so "Once this is done" or "When this ships" only delays it. Business Value comes only
  from what you were told or can read: never invent a figure or a goal, never work out a new one
  from a given figure ("three days at each close" is not "36 days a year" unless the person says
  so), and never leave a bracketed gap in its place.
- **Done when** is how the team will check that the objective was met and the value arrived: two to
  five results someone can check, each one that passes or fails. "Every partner's invoice for the
  month goes out from the platform on the first" and "finance spends under an hour on billing that
  month" validate the milestone; "the invoice template is built" is a task under it, and "all
  stories are closed" proves only that work happened. The rules in [Requirements](requirements.md)
  hold, at this level.
- **Children** are tracker links. Never list the stories or tasks in the body: the list goes stale
  the day one is added.

## Words in an epic

- **We are the actor.** The writer is on the team, so the team is "we": "We'll see which sources
  bring in revenue", not "the team will see…", which narrates from outside. Name a group by role when
  the milestone is for them: "Finance will close the month without the spreadsheet". Not "the
  owner", and not the company's name unless the company itself is the point (what it owns, its
  leads, its systems): "this gets us to this year's goal", not "this helps Lumen Home reach its
  goal". Never an abstraction or a system with a benefit ("so the platform handles large data at
  scale"), in a main clause or after "so": "we won't have to rebuild it as the business grows".
- **Every Business Value sentence is a gain the company can see.** A reason for the timing ("a change
  now costs a migration, later a backfill"), a dependency ("the reports in M2 wait on this"), a
  step toward something else ("gets us closer to one platform") or a consequence two steps removed
  is not value; cut it. When the person says a sentence makes no sense, the idea does not belong in
  that epic: cut it rather than rewording it.
- **No "nobody", "never" or "every" promise.** "Follow up with every lead", "nobody who has opted
  out will get a text", "nobody has to upload it by hand" and "nobody can see in one place" promise
  an outcome nobody can guarantee, even when the person said them. Full scope that is the
  milestone's point is different: "we'll move all twelve partners to send their data
  directly" names what we will do to a set we control, and stays. The line to cut is a
  promise about what will or won't happen to people. Say what the system will check or
  do ("The system will check each lead's consent and the opt-out list before a text message is sent,
  and won't send one that fails"), or what is missing ("There isn't one place where all of this can
  be seen").
- **Plain words for people who don't know the terms.** Name the thing the way the business knows
  it: "follow-up text messages", not "texts" or "the channel". Name the result instead of a broad
  verb: "the offer clicks and sales it brought in", not "what it earned". "Against today" names the
  pain the business feels in the systems it thinks about, not the system a plan's documents cite
  most.
- **Spoken English.** "Operations will be able to change routing in minutes", not "operations
  changes routing in minutes".

## Ask before writing the value

A placeholder such as "[value?]" hands the gap back to the reader and goes into the tracker as it
is. When what you were given and what you can read (the plan, the company's goals, its current
systems) do not say, for a milestone that remains after folding, what the team has or does today, what the gain would be
worth, or which company goal it serves, ask before drafting, and stop. Give only the questions,
grouped by milestone, with at most a one-line lead-in: the fewest that would let you write every
Business Value, each answerable in a line, and none about anything else: a Done when detail, such as how
close two totals must be, waits until that milestone is being worked on. When nothing says, always
ask both what the gain would be worth and which company goal it serves. "Today, how long do the account managers spend answering partners who ask
for their numbers?" "What would it be worth to us to stop?" Never put an example, a "such as" or a list of possible answers
inside a question, and never assume one: the point is to learn what is true. Draft once they
answer. When they tell you to go ahead without, write each Business Value from what is known, and say in a
note, not in the epic, what is still missing.

## Detail follows what the team knows

Write the milestone being worked on in full. Every later milestone gets its title, Objective and
Business Value, because the roadmap's order and the investment in it rest on them; a short Business Value built on
what the person told you beats none. Add Done when once a milestone becomes the one being worked
on: a guessed list for work not yet started is read as a commitment, and nobody remembers to
correct it. When work on a milestone turns up an unknown, change the epic then.

## Scoping a roadmap

- **Big and separate.** An epic is a large milestone the business would name, not a phase copied
  from a plan. Two milestones whose Objectives could swap Business Values are one.
- **One focus per milestone.** An Objective that needs "and" to join two goals is two milestones,
  or one of them is a story.
- **Each one reached on its own.** Once its Done when passes, something works that did not before.
  A milestone that only finishes when the next one does merges with it.
- **Order by dependency, then value.** What later milestones build on comes first; the number shows
  the order.
- **Few enough to read at a glance.** A roadmap of many small milestones is a task list.
- **A theme is not an epic.** A theme or initiative, such as "partner self-service", can run
  across several milestones, so it sits a level above them: a label on the epics, or the tracker's
  parent level when it has one. Each epic's Objective is that one milestone's step toward the theme.
  Some trackers put a milestone above epics; follow the tracker's own levels, and keep the focus
  where the milestone lives.

## Reviewing epics

Check the set against the scoping rules first, then each epic against the shape and the words. The
usual faults:

| Fault | Fix |
|---|---|
| The epic is task-sized: one part, one component or one step of a plan | Make it a story or task under the milestone it serves |
| Two epics say the same thing at different sizes | Fold them into one milestone |
| The title is a sentence or a technical name | The focus in two or three words, numbered |
| The body lists steps, stories or a design | Keep the Objective, Business Value and Done when; the work belongs in the children |
| The Objective says what gets built but not why | Restate it as what will be true, and put the why in Business Value |
| The Business Value is one long paragraph doing several jobs | One short paragraph per gain, each with its own "today" |
| The value is missing, a bracketed gap, or only a "so" clause | Write Business Value as the sell, asking for what you do not know |
| A Business Value sentence is a timing reason, a dependency or a step toward something else | Cut it |
| A Business Value sentence describes what we'll build or how, or restates the Objective | Move it to the Objective or a ticket, or say what it gets the company |
| "The owner", the company's name or a system is the actor | Make "we", or the group it is for, the actor; "the team will…" narrates from outside |
| A "nobody…" line or a promise for every person | Say what the system will do, or what is missing today |
| A distant milestone carries a detailed plan | Cut it to the title, Objective and Business Value until it is the one being worked on |

## Working with the person

Show one version, never a stack of options or caveats. When the person questions a line, change it
and show only the changed line, with at most one short note on what it implies. When they flag a
line in an epic already in the tracker, they want it fixed there: make the change, or say plainly
what stops you, rather than offering it.
