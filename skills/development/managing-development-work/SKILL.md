---
name: managing-development-work
description: Use when taking on, scoping, planning, delivering or finishing development work — a ticket, feature, bug fix, refactor or configuration change — including deciding what actually needs building, breaking a large or vague request into pieces shipped one at a time, picking up or resuming work from an earlier session, handing parts to other agents or subagents and integrating what they return, and deciding when it is done. It supplies the work contract, the least-work order of solutions, end-to-end slicing, handoffs for delegated work, a brief that survives sessions, and proof. Do not use it to diagnose a failure of unknown cause, or to write a ticket for people to read.
---

# Manage development work

Deliver the requested outcome with the least new code that fully solves it, and prove it. Be lazy
about the solution and never about the reading: the smallest change is only small once you know
everything it has to reach. This skill coordinates the work; a stack's own skill owns how to write
its code, tests and migrations.

## 1. Take the work in

First look for state the work already has: a brief for this outcome where briefs are kept, a plan,
or a branch with commits for it. When one exists, resume from it as [Tracking](references/tracking.md)
describes rather than starting again, because a restart rebuilds scope that was already settled.

Turn the request — or the ticket it arrived as — into one contract before choosing anything:

- **Outcome:** what the requester receives. A ticket's Goal is this.
- **Proof:** the observable checks that tell complete from plausible. A ticket's **Done when**
  lines are these; never rewrite them to fit what was built.
- **Scope:** what may change, and what is excluded. A ticket's **Not included** is excluded.
- **Preservation:** behavior, data, compatibility and interfaces that must not change.
- **Authority:** what was asked for, and which later actions still need approval. Investigating,
  planning and implementing are separate authorizations.

When the work arrives as a handoff from another agent, the handoff is the contract: its boundary is
the scope, its stop condition is authority, and it is reported back in the form it asks for.

Write the outcome and proof in the turn before the first edit — one line each for direct work, the
head of the slice list otherwise. The requester can correct a wrong contract before any
code exists, and a contract kept only in your head drifts toward whatever got built.

Read the repository rules, then the code, tests and docs the change touches. List every place it
must reach: callers, tests, fixtures, configuration, exports, documentation. That list is the
scope; a feature nobody asked for is not. Ask the owner only when the answer cannot be found and
would change the outcome or the authority — a gap in a ticket goes back as a question, not a guess.

## 2. Size the work

Decide this before choosing a solution, because it decides whether the work is sliced at all:

- **Direct work** — one contained change with a known cause: the outcome and proof lines, then the
  change. No slice list, no plan, no brief.
- **Bounded implementation** — one coherent outcome inside a known boundary: the contract, then one
  slice.
- **Sliced delivery** — the work is large: it holds more than one outcome, crosses several
  components, or will not be proven in one working session. A request to "get this going", "ship
  what you can" or "work out where to start" is this, even when only the first slice ships now.
  Write the slice list before any code, deliver one slice at a time, and keep a brief.
- **Planned delivery** — dependent steps with staged compatibility, or a handoff to another
  implementer: write an implementation plan with the planning guidance, one task per slice; this
  skill executes it, integrates each task and proves the whole.
- **Discovery** — one unknown that changes the approach: ask the one question, read only what
  answers it, and stop.

## 3. Find the least work that solves the problem

Take the first rung that fully works, and record which one and why:

1. **Does it need to exist?** Drop options, flexibility and features the outcome does not need,
   and name them in one line. A vague request gets the smallest version that does the core job.
2. **Is it already here?** Reuse the helper, component, service or pattern the codebase has, the
   way the surrounding code uses it.
3. **Does the framework or the language do it?** The framework the project is built on comes
   first: its validation, authorization, queues, scheduler, mail, cache, HTTP client and test
   helpers replace code you would otherwise write and maintain. Then the standard library or the
   browser. The project's own component beats a native one.
4. **Does an installed dependency do it?** Never add a dependency for a few lines.
5. **Is it a setting or one readable line?** Change the configuration before writing code.
6. **Does a maintained package do it?** For a whole system (payments, search, PDFs, imports,
   sign-in with another provider), add a widely used, maintained package rather than build one,
   because its bugs are already found and someone else keeps it current with the services it
   talks to.
7. **Only then** write your own: when it fits the business better than any package does, or the
   code stays small enough to maintain. Write the minimum that works, in the structure the
   codebase already has, and say in one line why the framework and packages did not fit.

**Add nothing on the way:** no abstraction, wrapper, type conversion, option, configuration or "for
later" code the outcome does not need. The ladder alone stops at "the minimum code", which a wrapper
or an option can pass for, so rule them out by name. Keep values in the form the platform gives
them, prefer deleting to adding, and between options of equal size take the one correct on edge
cases.

**Never cut** validation at a trust boundary, handling that prevents data loss, security,
accessibility, compliance (consent, opt-out, Do Not Call) or anything the requester asked for. These
are the lines a smaller version must still carry, because the cost of missing them lands on users.
Code you move or merge keeps its own: a consolidation that drops a guard is a regression.

Shape a large request before cutting it: find what is going wrong today, set what the outcome is
worth, and split a grab-bag ("redesign X", "v2") into separate outcomes, each with its own contract.

## 4. Slice the work

Slice vertically: each slice is a thin path that works end to end and can be observed. Never slice
by layer — schema, then API, then interface leaves everything nearly done and nothing usable. Start
with the riskiest core path; check each slice has one outcome, its own proof, and fits one working
session. Mark nice-to-haves `~`; they are cut first. Read [Slicing](references/slicing.md) when a
slice resists splitting or the obvious split looks wrong.

```markdown
Outcome: <what the requester receives>
Proof: <the observable checks; a ticket's Done when lines, unchanged>

1. [x] <outcome> — rung: <2, reuses X> — proof: <observed check>
2. [ ] <outcome> — rung: <7> — proof: <check> — after: 1
~ <nice-to-have, cut first>
```

Write the list in the turn, after the contract and before the first change: a list written afterwards
describes what was built instead of deciding it. When the environment has a task-list tool, mirror
the slices there for the session; it rarely outlives the session, so it does not replace the brief.
Finish and prove one slice — its test passing, its check observed — before writing code for the
next, because a defect found later sits under code that already depends on it. A slice waiting on a
credential, a service or an owner decision waits as a named slice; never build it on a guess or
behind a stub that pretends to work.

## 5. Keep a brief when a slice stays open

Keep one short brief of current state — not a diary — whenever a slice will still be open at the end
of the turn, deferred and `~` slices included, or part of the work is delegated. A compaction or an
interruption cannot be predicted, so the open slice is the signal: write the brief as soon as the
slice list exists, and resume from the first unproven slice, not the last thing described. Read
[Tracking](references/tracking.md) for its shape, where it lives so a later session finds it, and when
to update and remove it.

## 6. Delegate a part

Hand a part to another agent or subagent when it has an edit boundary of its own, or when finding its
answer means reading far more than the answer is worth keeping in your context. Do a lookup or a
few-step change yourself: writing the handoff and checking what returns cost more than the work.

- Decisions, dependency order, integration and the final report stay with you; a delegate owns only
  its part.
- Parallel delegates never edit the same file. Give each its own files and keep the shared one (an
  entry point, a router, a registry) for yourself to wire once both return; two agents editing one
  file overwrite or half-merge each other's work.
- The delegate knows the repository and your handoff, and nothing of this conversation. Write the
  handoff from the slice's contract with the template in [Coordination](references/coordination.md).
- What returns is a claim. Read the diff and rerun its focused proof on the integrated result
  before anything builds on it. Update the brief when a handoff
  goes out or comes back.

## 7. Build, coordinate and hold the line

Take each slice through the same order, because a defect costs least in the step that makes it:

1. **Plan:** the files the slice touches, the test that proves it, and its steps, before the first
   edit. Direct work keeps this to its outcome and proof lines.
2. **Load every skill that covers the slice's stack and work,** and build to it the first time; a
   practice met only in review costs a second pass.
3. **Build** the slice and its test.
4. **Review** the slice's diff with a review subagent when one is available, given the diff and
   the contract, not your conclusion, since an agent reading its own work approves it. Fix findings
   inside the scope and report the rest, with no second round. Direct work skips this for the
   self-read in step 8.
5. **Test** the final code with the slice's own tests only.

While you build:

- Finish everything the change breaks: callers, tests and fixtures. New logic with a branch, a loop,
  a parser, money or security leaves one small test; trivial changes need none.
- **Write code for its test.** A database stores the application's state; the rules belong in
  code that takes data and returns a result, testable by passing it data. When designing or
  writing a piece, decide how it will be tested and shape it so that test is cheap, because code
  that can only be tested against a database gets slow tests with untested edges:
  - put each rule (a calculation, parse, validation, decision or format) in a small function that
    takes values and returns a result, with no query, request, file or clock inside it;
  - keep the query, request or file access at the edge, thin enough that one wiring test proves it;
  - pass in time, randomness and configuration instead of reading them inside the rule;
  - pass the facts the rule decides on (a date, an amount), not a yes or no a query already
    decided, which would leave part of the rule in the query.
  The rule's unit test then needs no database, server or mock of the project's own code.
- **Keep tool output small.** Every line a command prints stays in your context for the rest of
  the session, paid for on every later turn and pushing earlier work out when context is
  compacted. Search before reading, count before listing, read a large file in ranges, and send
  long output to a file, then show its summary and the lines that matter (`tail`, `grep`, `head`).
  Never cut output blind: a filtered run that hides the failing line costs more than it saved.
- **Time is money:** the owner pays for your time and the machine's. While building, run the
  narrowest check that covers the edit, because a full suite after each edit repeats work.
- Start anything slower than about a minute (a full suite, a coverage or release build) in the
  background, chained into one command when there are several, and do the docs, the README or the
  report while it runs, editing nothing it compiles. Never poll it or sit waiting, because
  waiting does no work.
- Run the full gate (whole suite, build, end-to-end) once, when the slices you deliver now are
  done and before the report, never per slice or per delegated part: a full run after each
  repeats work the final run does again. Report a run that takes far longer than the project says, because
  contention or setup is usually the cause and the next agent pays it too.
- A deliberate shortcut gets a comment naming its limit and when to upgrade, so "later" is findable.
- New scope that surfaces becomes a `~` or a later slice, never part of the slice in progress. When a
  slice runs past double its expected size, stop and re-slice.
- Never infer a refactor from a feature or bug request.
- Add evidence only for a named risk: auth or secrets, money, schema or stored data, production,
  public contracts, concurrency. Read [Coordination](references/coordination.md) for the risk
  responses.

## 8. Prove the work and hand it over

Done means every **Done when** line traced to observed evidence: focused checks and the repository's
gate passed, a representative path produced the expected result, named risks have their proof, and
temporary files and processes are gone. A clean exit status, a started process or "should work" is
not proof.

Before the report, read your own diff as a reviewer would: each rule decides from facts and lives
in one place, nothing runs twice or for nothing, side effects happen after the commit, every name
the code calls exists in the installed version, and nothing was added that the task did not ask
for. These are the defects that pass their own tests.

End with this report, so the requester checks each claim instead of trusting it. Direct work gives
only the last three parts.

```markdown
Slices: <the slice list, each slice naming the existing code it reused and its proof>
Done when:
- <each Done when or proof line> — <the test or command output that met it>
Skipped or not checked: <one line>
Risk: <anything the requester must know, or none>
```

Deferred slices stay in the list and in the brief, each with the proof that would close it. A pull
request, push or release happens only when asked or required by the repository, under its GitHub
workflow.

Read [Sources](references/sources.md) when auditing or changing a rule here.
