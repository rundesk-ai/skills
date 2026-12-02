# Requirements

The **Done when** list is what the team checks to know the work is finished for the user, and
what the builder plans from. Every line costs someone work, so the best list is the shortest one that meets
the goal and lets nobody argue about whether it was met.

## Each line

- **An outcome the user would notice** if it were missing, in their words: "Shoppers' answers are
  still filled in after they go back." A task has no user to notice it, so its lines are results
  someone can check: "The count of last year's orders in the warehouse matches the order system." The guarantees that make it trustworthy — formats, versions,
  retries, duplicates, mappings, response codes — are the build, and the implementation planning
  derives them. A line naming a component, a technology or a test case is describing the build;
  when a technical fact really matters, it is a technical note with its reason.
- **Direct and short.** About ten words, written as a sentence a person would say: "Brokers see the
  partner's reason on each returned lead", "Operations can change a routing rule without a
  release". An ability takes "can"; "Operations changes a routing rule" is a spec line, not
  English. Past fifteen words it is usually two lines or carrying detail.
- **Names what it checks and against what.** "Reports show the same totals" can't be checked by
  someone who wasn't there: which report, totals of what, the same as what? Write "The monthly
  order totals in the finance report match the order system's totals for the same month".
- **Says how we'll confirm it.** A line is the check, not the end state: what someone runs, opens
  or counts, and what they should see. "The repo is in the organization" states an end state;
  "A test push to the organization's repo runs the checks, and they pass" is how we'll know. Name
  the evidence once, plainly, and skip the obvious step any competent person takes on the way.
- **Passes or fails.** Two people checking it reach the same answer, or the task never closes.
  *Clear, easy, fast, reliable, better, properly, nicely, user-friendly* pass nobody's test; write
  what someone would see instead — "the error says the text was not sent and why". When the bar
  needs a number the person did not give, ask for it before drafting; never invent one or leave a
  placeholder in the line. A time is the delay the user lives through — "blocked within one day
  of opting out" — never the system event behind it ("after the next sync"), which hides whether
  the delay is acceptable; the event is a technical note giving the reason.
- **A rule kept elsewhere is linked.** "Follows the approved contact limits" passes only once that
  approval exists and can be read; link it, or ask whether it exists before drafting.
- **One requirement per line**, as many lines as the work holds; merge lines that say the same thing.
- **Conditions that must not change** get a line only when the user would notice if they broke:
  "Recipients are unchanged."

## What belongs on the list

- **Only what was asked.** A line nobody requested reads as agreed scope, and gets built. Add one
  only when the context — the conversation, an old task, the code — shows the requested outcome
  fails without it, and say why in a note: staging gains "never sends to live partners" because
  the code defaults to live partner addresses, and that reason is a technical note. Work *beyond* the outcome, however sensible, is a
  note suggesting a separate job, not a line.
- **Not the common sense.** "Use test data", "keep keys out of the task", "don't touch production
  while testing" are things nobody competent would do; stating them buries the lines that matter.
  Neither is a line any finished version of the work would pass anyway ("the code is committed",
  "the ticket is updated"). Keep one only when this work makes the mistake likely, and say why.
- **Five lines or fewer.** A list past five holds two outcomes (propose the split) or the plan's
  steps (they stay on the plan page the ticket links to). A compliance rule keeps its line, one line
  per rule, never one per step. When a review adds a line, take one out or say in a note which
  outcome it belongs to.
- **The smallest complete list.** Judge each requested line by whether the goal fails without it.
  Keep requested extras — the person decides — but name the smaller first version in a note. The list
  is the gap between today and the goal: a line the system already satisfies is not new work, so
  drop it and say what already exists in a technical note. When you cannot see the system, do not
  guess — a wrong "already exists" leaves a hole nobody owns. Ask the person; when they cannot say,
  keep the full expectation and add a technical note asking engineering to confirm what exists. Word each line
  at the lowest bar that meets the goal: "the customer receives the quote" leaves the cheap route
  open; "delivery is tracked in real time" forces a bigger build.
- **Never trim** compliance (consent, opt-out, Do Not Call), security, data loss or accessibility.

## Rewriting a technical task

Find who the work is for, then collapse its requirements into the few outcomes that user would
notice. Translating them one for one produces the old spec in plainer words — accurate, and still
unreadable outside engineering. Keep only the technical facts engineering would otherwise miss, as
technical notes with their reasons; the rest is the build. Apply the same
filter to what the original excluded: carry its real scope limits into **Not included**, and drop
its common-sense ones ("no real consumer data", "no production credentials") like any other.
