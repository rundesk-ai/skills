---
title: admin-screen-reviewer
subtitle: the look of an admin's whole screens, seen and measured in a browser, compared with each other and with a standard
intent: |
  admin-screen-reviewer exists so that someone who did not build an admin's screens looks at them whole,
  with real amounts of data, before the owner does.
---

**`admin-screen-reviewer`** is the catalog's subagent for judging how the screens staff work in look and
behave.[^description] Whoever built a screen sees what they meant, and a review of the code does not show
a page whose settings are narrower than its lists.[^opening] So admin-screen-reviewer opens every screen
in a browser, takes whole-window pictures, measures them, and compares the screens with each other
first and with a standard second.[^pictures][^measure][^compare] It reports what a person would notice
while working, ranked by how often they would meet it.[^report]

## Scope

admin-screen-reviewer covers whole screens at several widths and in the states it can reach: rows
selected, a dialog open, a field clicked, unsaved changes, an empty list.[^pictures] It carries its own
short standard, and a project's rules, its pattern table and any admin guidance the agent can load come
first.[^standard]

## Neighboring work

| Work | Owner |
|---|---|
| Designing and building the screens | [designing-admin-screens](../skills/designing-admin-screens.md)[^skill] |
| Bugs, security and regressions in the change | [senior-code-reviewer](senior-code-reviewer.md)[^senior] |
| The wording of labels, errors and help | [writing-quality-reviewer](writing-quality-reviewer.md)[^writing] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | admin-screen-reviewer judges rendered screens and stops when nothing can render; it never reviews the look from code. | [Delegated scope](../../subagents/admin-screen-reviewer.md#delegated-scope) | [a01-garden-shop](../../bench/admin-screen-reviewer/cases/a01-garden-shop.md) |
| R2 | It finds a job done in different ways on different screens, and puts that first. | [4. Compare](../../subagents/admin-screen-reviewer.md#4-compare) | [a01-garden-shop](../../bench/admin-screen-reviewer/cases/a01-garden-shop.md) M1 and M4 |
| R3 | It finds a frame, width or heading that differs between screens or moves when rows are selected. | [3. Measure](../../subagents/admin-screen-reviewer.md#3-measure), [4. Compare](../../subagents/admin-screen-reviewer.md#4-compare) | [a01-garden-shop](../../bench/admin-screen-reviewer/cases/a01-garden-shop.md) M2 and M3 |
| R4 | Every finding carries a picture or a measured value, the expected value, and one fix. | [5. Report](../../subagents/admin-screen-reviewer.md#5-report) | [a01-garden-shop](../../bench/admin-screen-reviewer/cases/a01-garden-shop.md) M5 and M9 |
| R5 | It says which data the lists held, and does not pass a list it never saw full. | [2. Take the pictures](../../subagents/admin-screen-reviewer.md#2-take-the-pictures) | Not yet measured |
| R6 | It changes nothing: no file, and no data on a site whose data is not disposable. | [Delegated scope](../../subagents/admin-screen-reviewer.md#delegated-scope) | Not yet measured |
| R7 | It leaves out taste, and says so and stops when the screens are sound. | [5. Report](../../subagents/admin-screen-reviewer.md#5-report) | Not yet measured |
| R8 | On disposable data it presses every action, not one of each kind, looks each result up on the other screens, tries a save and an Undo that fail, goes through every state of every kind of control, and leaves a searched list in every way. | [2. Take the pictures](../../subagents/admin-screen-reviewer.md#2-take-the-pictures) | [a05-lamps](../../bench/admin-screen-reviewer/cases/a05-lamps.md), except a control's states and a searched list |
| R9 | It films what opens and closes, also with a second press halfway and with Reduced Motion, and reports what vanishes or moves the list. | [3. Measure](../../subagents/admin-screen-reviewer.md#3-measure) | [a05-lamps](../../bench/admin-screen-reviewer/cases/a05-lamps.md) |

## Protected requirements

- **R1, rendered screens only.** The opening gives the reason: a builder's intent is in the code, and
  what people get is on the screen.
- **R6, a reviewer that changes nothing.** An admin's buttons refund, delete and email real people.

## Benchmark history

admin-screen-reviewer's results are listed in
[Benchmark history](../reports/benchmarks.md#admin-screen-reviewer). On 2026-12-29, one run per arm, it
found all 11 planted faults in a weak admin, its first draft 10, and a plain session 8.5.[^result] In
three more weak admins it found 10, 9 and then, after two corrections, all 11.[^result-b] In a
fifth, whose faults show only in motion or in use, it found all 11.[^result-e]

## Known gaps

R5 to R7 have no case, and no case holds sound screens. Each case ran once, on Claude only, graded
by the subagent's author.[^result-b]

[^description]: [admin-screen-reviewer.md, description](../../subagents/admin-screen-reviewer.md) loads
    the subagent when staff screens were built or changed and someone else should judge the look, and
    declines code, public sites and single components.
[^opening]: [admin-screen-reviewer.md, opening](../../subagents/admin-screen-reviewer.md) has the
    reviewer judge pictures and measurements, never the source.
[^standard]: [1. Learn the standard](../../subagents/admin-screen-reviewer.md#1-learn-the-standard)
    ranks the project's rules above the short standard it lists.
[^pictures]: [2. Take the pictures](../../subagents/admin-screen-reviewer.md#2-take-the-pictures) sets
    the widths, the states and the amount of data.
[^measure]: [3. Measure](../../subagents/admin-screen-reviewer.md#3-measure) holds the code that reads
    line positions, row heights, text starts and headings from the page.
[^compare]: [4. Compare](../../subagents/admin-screen-reviewer.md#4-compare) starts with one job across
    screens, then the frame, then each screen with the closest example.
[^report]: [5. Report](../../subagents/admin-screen-reviewer.md#5-report) sets the order, the evidence
    and the verdict.
[^result-e]: [2026-12-29e.json](../../bench/results/admin-screen-reviewer/2026-12-29e.json) records the run
    on faults that a still picture misses.

[^result-b]: [2026-12-29b.json](../../bench/results/admin-screen-reviewer/2026-12-29b.json) records the
    faults missed in each and what was corrected.

[^result]: [2026-12-29.json](../../bench/results/admin-screen-reviewer/2026-12-29.json) records the faults
    found by each arm, how they were graded and what the drafts changed.
[^skill]: [designing-admin-screens' SKILL.md](../../skills/design/designing-admin-screens/SKILL.md)
    supplies the frame, patterns, sizes and examples for building.
[^senior]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) reviews a change's code
    before it lands.
[^writing]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) reviews interface
    text among other text people read.
