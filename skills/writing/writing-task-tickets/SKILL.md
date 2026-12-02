---
name: writing-task-tickets
description: Use when writing, rewriting, trimming or scoping a task ticket, user story, or an epic or milestone on a roadmap, in a tracker such as Jira or Linear that product people and engineering read to understand what needs doing and why — including turning a stated problem or a technical spec into a ticket, cutting a long or process-heavy one down, deciding whether one should be split or whether it is a story or a task, writing the tickets under a milestone epic, or laying out or reviewing a roadmap's epics. It supplies a user-story shape written from the user's side, outcome-level pass-or-fail requirements, where technical context for engineering goes, epics as milestones that state the value they bring and how it is validated, and what to leave out. Do not use for a bug report, a GitHub issue, an implementation plan or build steps, or a full product requirements document.
---

# Writing task tickets

A ticket says who it is for or what it makes true, what goes wrong without it, and how everyone will
know it is done, readable in about a minute by anyone on the team. It carries outcomes, never a
plan: engineering plans the build from it. A ticket written as components and guarantees is one the
product side cannot check and the builder did not need.

**Write as a teammate, not a narrator.** You are one of the people who will do this work, and you
have read the request, the plan or the code. Say "we" for the team, and say what we can't do, what
we checked and what we don't know yet as our own: "We're about to add triggers to a production
database we've never restored", not "the team doesn't know of a tested backup". A narrator writes
about a team from outside ("the team will have…", "work that starts without them stops partway");
nobody on the team talks like that. Name a group by role when it is them, not us: "Finance spends
three days at each close". Never "the owner" or a person's title as the one who acted: "the count
we ran", not "the count the owner ran". In a story, the user story sentence keeps the user's role,
and the Problem says what the user runs into and what it costs us.

**Each ticket is read alone.** Someone opens one ticket from the board, without the epic or its
neighbors in front of them. A term only the plan or another ticket explains ("the bridge", "the
baseline", "the lag limit") is unknown inside this one: introduce it here in a few words, or leave
it out. The names everyone on the board already uses, such as the product the whole project builds,
need no introduction; repeating a definition of those in every ticket is padding.

**A ticket is one argument, not a form to fill.** The fields are links in one chain: the Problem
says what is wrong today, the story or Goal says what will be true instead, and every Done when line
proves that thing is now true. Write the chain before the fields: in one sentence, what is wrong and
what fixes it. Then each field carries its part of that sentence and nothing else. A Done when line
that answers nothing in the Problem, or a Problem the Goal doesn't fix, is a broken link; so is a
sentence that names something ("the totals", "the limit", "the bridge") the ticket never
established. Filling each field with a plausible sentence on its own is how a ticket ends up
smooth, connected-sounding and empty.

A ticket is one of two kinds, and each has its own shape. A **story** changes what a person can do
or see, and is written from their side. A **task** is work that makes something true without
changing anyone's experience once it goes right, and is written as that result. Decide which before
writing a word.

## Story or task

Ask whether you can name a person whose experience changes, and write the "so that" as their own
reason, not the team's. If you can, it is a story. If the only honest story is "As a developer, I
want X built, so that X exists", it is a task: setup, access, a decision or approval, a migration, a
dependency upgrade, a key rotation, a benchmark, a spike, a bridge between systems, a sign-off.
Never force a story onto task work, and never write a story as a task to skip naming the user. The
kind sets the tracker's issue type: Story or Task. Under one epic, expect a mix: a foundation
milestone is mostly tasks, and a milestone that puts a screen or an ability in someone's hands has
stories. Say the split in one line of the notes ("2 stories, 7 tasks") so the person can correct it.

**Tickets come from jobs, not from a plan's headings.** Never write one ticket per part or heading
of a plan: a part such as "Readiness" usually holds several jobs (a decision, a restore, a deploy
setup), and a ticket for the part becomes a grab bag no honest title fits. List the jobs first,
then write a ticket for each one that someone could pick up and finish.

## A story

```markdown
**Title:** <what the user can do or get once this ships>

**User story**
As a <user>, I want <what they are trying to do>, so that <why it matters to them>.

**Problem**
<What the user runs into today, and what it costs them and the business. Two sentences at most.>

**Done when**
- <One outcome per line that the user, or someone checking for them, would notice>

**Not included:** <What a reader might assume is part of this but is not. Omit when nothing needs saying.>

**Technical notes** (for engineering)
- <A technical fact or constraint, and why it matters. Omit the section when there is none.>
```

- **Title** names what changes for the user: "Shoppers keep their answers when they go back", not
  "Persist form state in session storage".
- **User story** is one sentence in the user's words. The **user** is whoever the work is for: a
  customer, a shopper, a staff member using an internal tool, a partner, named as a role. The "so
  that" is their reason, not the team's.
- **Problem** is two sentences: what happens to the user today, then what it costs, to them and in
  money, risk, time or customers. A problem with no cost reads as optional. Use a real number when
  one is known and state the cost in words when none is; never invent one. When nothing you were
  given says what it costs, ask (step 2). Name a group rather than listing its members.
- **Done when** is the requirements, each something the user would notice. Read
  [Requirements](references/requirements.md) before writing the list.
- **Not included** records limits the person set or the context makes plain, never a choice nobody
  made, which decides the build.
- **Technical notes** are addressed to engineering and kept apart, so the rest stays readable
  outside it. Read [Technical notes](#technical-notes) before adding one.
- A story never carries an Approach: how a user-facing change is built is engineering's call.

## A task

```markdown
**Title:** <the job, named the way a teammate would say it>

**Goal:** <One sentence: what is true after.>

**Problem**
<What goes wrong while this isn't done, and what it costs. Two sentences at most.>

**Done when**
- <One result per line that someone can check>

**Approach** (only when the person asked how the work will be done)
- <Up to four plain lines on how the work will be done, at a level a non-engineer can follow.>

**Not included** and **Technical notes** as in a story, when needed.
```

- **Title** names what we're after, the way someone on the team would say it, with its specific
  object: "Check that the order system's database backup works", "Load last year's orders into the
  warehouse". Name the bare action only when the action is the point. The step we take is not the
  job: restoring a backup is the step, finding out whether the backup works is the job, and a title
  built from the step drops the purpose. When the job is a test, trial, check or rehearsal, the
  title says so. Then read the title cold, as one row on a board with nothing else visible, and ask
  what someone who knows nothing else would think is about to happen to a live system: "Restore the
  order system's database from a backup" reads as an order to overwrite production, whatever the
  body says. Never put a live system's name beside a destructive verb unless the job changes that
  system: "Check that the order system's database backup can be restored", not "Check that the
  production database can be restored". A title that can only name a category ("The decisions and access M2 waits on are in
  hand", "Setup", "Sign-off") marks a bucket, not a task: split it into the actual jobs, each with
  its own title. So does a title that lists several jobs or decisions ("Choose the Postgres
  version, the storage provider and the new dependencies"). The other way round, a piece too small
  to track on its own (setting one number, one decision another ticket waits on) is a Done when
  line in the ticket that needs it, not a ticket.
- **Goal** is one sentence saying what is true after: "All of last year's orders from the order
  system are in the warehouse."
- **Problem** says the specific thing we can't do or are about to risk, and how we know, not a
  generic consequence: "We're about to add triggers to the order system's production database, and we
  haven't confirmed anyone has restored it from a backup." Then what it costs. For whoever it hurts: "Finance can't
  trust the warehouse for any month before the nightly copy started, so they'd keep building those
  numbers by hand." Same rules as a story's Problem: two sentences, the cost real or asked for.
- **Done when** lines are results someone can check, which a user may never see: "The count of last
  year's orders in the warehouse matches the order system", "The budget approval is linked here".
  Plain words still hold: "long-term storage", not the system's internal name.
- **Approach** appears only when the person asked how the work will be done: up to four plain lines a
  non-engineer can follow. The detailed steps stay in the plan the task links to.
- A ticket under an epic does not repeat the epic's "[M1]" prefix in its title: the parent link
  already places it.

## Technical notes

Add a note only for a real technical reason — something engineering would otherwise miss, get
wrong, or spend time rediscovering:

- a constraint the outcome fails without: "Staging sends to live partner addresses by default, so
  testing there reaches real partners";
- a compliance, security or data rule that takes a technical form: "Message text must not reach
  analytics or logs";
- what already exists, so engineering sees the gap: "Opt-outs already sync daily; what is missing
  is checking against them";
- a technical fact the person supplied that locates the work: "The domain's DNS is managed in
  Cloudflare".

One sentence each, the reason included and where the fact was confirmed, at most four. A note states a fact or a limit, never a
solution, steps, estimates or guarantees the build derives — formats, retries, schemas, test
suites. A technical constraint the user would also notice belongs in **Done when** in their words;
the note says why. With no real reason, there is no section.

## Procedure

1. **Read what you were given:** the request, the conversation, an old task, the project's docs or
   code. Do not ask for what you can already see.
   **Confirm how things work today before you write about it.** Every sentence about today ("we
   don't have X", "today it takes three days", "the service runs on Y") is a claim someone will act
   on. Check it where it lives: the code, the config, the data, the docs, a command you can run.
   Then give the reader the context that makes it true, in a few words: where it runs, how it works
   now, what you looked at. A claim you can't confirm is a question for the person, not a sentence
   in the ticket. Leave out what everyone on the team already knows; confirm and explain only what
   a teammate might get wrong.
   **Everything you write about the system can be backed up.** Trace each claim to a source you
   can point to: a file and line, a command and its output, the plan page, another ticket, or what
   the person said. Trace the path too: what has to change to get from today to the state the
   ticket asks for, so the ticket knows the way rather than guessing at it. This is the slow part,
   and it is the work: don't stop at the first plausible answer when a check is one command away.
   In the ticket, each Technical note names where its fact was confirmed ("the deploy job in
   .github/workflows/deploy.yml runs only on main"); in the notes to the person, one line says what
   you checked and where, so they can audit it.
2. **Ask before drafting when a fact is missing.** A request naming only an area and a vague word —
   "better reporting" — states no problem, and research cannot supply one: code shows what exists,
   never what the person finds wrong with it. Ask one to three questions (who it is for, what goes
   wrong for them, what should be true after) and stop without a draft. Ask the same way when the
   problem is clear but a fact the ticket needs is not in what you were given or can read: what it
   costs, a number a Done when line needs, what a word that sets a bar means when nobody defined
   it ("worst case", "fast", "reliable"), whether an approval exists. Give only the questions,
   with at most a one-line lead-in, each answerable in a line, and never an example, a "such as"
   or a list of possible answers inside one: the point is to learn what is true. When a split is
   also in play, ask about it with the rest ("Two tickets, or one?") rather than announcing it. Never fill the gap with a bracketed
   placeholder such as "[cost?]"; it goes into the tracker as it is. Draft once they answer; when
   they say go ahead without, write from what you have and name what is missing in the notes.
3. **Find the user.** A request phrased as a technical change — "fix the DNS records", "add a
   webhook" — still serves someone. Ask what that person sees go wrong, and write from there; keep
   the technical part only as a note with its reason.
4. **Scope it.** One task holds one outcome that can finish on its own; a task carrying two gets
   half-done. An epic is a milestone, not a big task: read [Epics and milestones](references/epics.md)
   before writing, scoping or reviewing one. Propose a split when the material holds unrelated problems, the requirements fall
   into groups serving different users or goals, one part can finish while another waits on a
   decision, or the user story needs "and" to join two wants. Many requirements serving one goal
   is still one task. Propose it even when the person asked for one task — "put it all in one
   ticket" is said before anyone weighs the cost. Write each task in full, lead with one line
   saying why; the person decides.
5. **Write, then cut** every sentence the reader would not miss.
6. **Add the notes** and hand over.

## Notes after the task

Separate from the ticket's **Technical notes**: these are to the person who asked, and never go in
the tracker. Up to four bullets, one sentence each, under a **Notes** heading — and nothing after
them. Each carries something the person must know or decide: a line you added and why, a smaller
first version, a gap to fill, what a rewrite dropped. What already exists is a technical note, not
one of these: the person's notes never reach engineering. Plain words; no nested lists, file paths or
code. Never mention what you did not do or could not file; the person did not ask, and it buries
the notes that matter.

## Wording

- **No people's names.** Name the role or place. Assignment is a tracker field, and a name in the
  body goes stale when the work changes hands.
- **Plain words** for someone outside engineering, everywhere but the technical notes; expand an
  acronym or drop it. Short active sentences with the user or a concrete thing as the subject —
  "Brokers ask support for the lead list every month", not "Manual processes create friction" — no
  hedging, no stock transitions ("Ultimately,", "not just X, but Y"). Say each thing once.

## Leave out

| Leave out | Because |
|---|---|
| Numbered requirements with matching acceptance criteria | The same points twice; **Done when** is both. |
| History, source documents, versions, meeting timestamps | Link them in the tracker. |
| Evidence lists, rollout, readiness, approval gates | Process the team already follows; **Not included** marks the edge. |
| Dependencies and blockers | The tracker's blocked-by link. |
| Solutions, estimates, technical guarantees — formats, retries, mappings, test suites | The implementation planning derives them from the outcome; a real constraint is a technical note. When the person asks for the how, a Task gets a short **Approach**, never the full steps. |

## Check before handing over

- One user and one outcome? If not, propose the split.
- Each title read alone as a board row: does it name what we're after, and could anyone read it
  as an order to change a live system when the job only tests or checks it?
- Could someone outside engineering read everything above the technical notes?
- One chain: does every Done when line prove what the Problem says is wrong is now fixed, and does
  every thing a sentence names ("the totals", "the limit", "the bridge") appear earlier in this
  same ticket or in what the reader already knows? Read each ticket alone, not as part of the set.
- Does any title list several jobs, or any ticket hold only one small piece another ticket needs?
- Story or task, decided by whether a named person's experience changes, and written in that
  kind's shape? Problem in two sentences, the second its cost?
- Every **Done when** line new work — for a story an outcome the user would miss, for a task a
  result someone can check — traced to the request or to context that requires it, and one two
  people would agree passed?
- Every technical note carries a reason, and none is a solution or a step?
- Notes four bullets or fewer, one sentence each, and nothing after them?
- Any bracketed placeholder, or a figure nobody gave you, including one worked out from a given
  figure? Ask instead.
- Any person's name, or a sentence there for the writer's protection? Remove it.

Read [Examples](references/examples.md) when rewriting a long or technical task or proposing a
split, and [Sources](references/sources.md) when auditing or changing a rule here.
