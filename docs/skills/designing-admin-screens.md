---
title: designing-admin-screens
subtitle: the screens staff work in, from one app frame and patterns decided once to measured sizes, example screens and the check of the look
intent: |
  designing-admin-screens exists so that every screen of an admin feels like the same well-made app,
  because the frame, the sizes and the way each job is done were settled before the first screen and
  the agent building them has seen what good looks like.
---

**`designing-admin-screens`** is the catalog's skill for the screens staff work in: admins, back
offices, consoles and internal tools.[^description] An admin built feature by feature drifts into
several ways to add a record and several page widths, and fixing complaints one by one leaves the cause
standing.[^opening] So designing-admin-screens has an agent open example screens, settle the app's
patterns in one table and build one frame before the first screen, then hold every screen to
them.[^target][^patterns][^frame] Where the rules of the project's owner differ from a default, the
owner's rules win.[^patterns]

## Scope

designing-admin-screens covers the frame, sizes, shared patterns, help and warnings, and the look of
lists, record pages, settings, reports and forms that staff use.[^frame][^choose][^help] It ships four
example pages with one stylesheet, and their pictures. A list, a settings page and a dialog also have a
picture of a weak version, with no code in the skill, so that none is copied.[^examples]

## Neighboring work

designing-admin-screens declines a public site, a landing page and a storefront.[^description] A screen
staff work in also loads [designing-ui-ux](designing-ui-ux.md), which holds states, errors, labels and
accessibility for any interface.[^ui-ux]

| Work | Owner |
|---|---|
| Interface states, error recovery, labels and accessibility | [designing-ui-ux](designing-ui-ux.md)[^ui-ux] |
| A campaign page | [designing-landing-pages](designing-landing-pages.md)[^landing] |
| Judging finished screens without having built them | [admin-screen-reviewer](../subagents/admin-screen-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | designing-admin-screens shows quality as well as describing it: example screens an agent opens before building, each beside a weak version with the reasons. | [1. Look at the target](../../skills/design/designing-admin-screens/SKILL.md#1-look-at-the-target), [examples.md](../../skills/design/designing-admin-screens/references/examples.md) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) conduct.1 |
| R2 | The app's shared patterns are decided once, written into the project before the first screen, and followed by every screen; the owner's rules win over a default. | [2. Settle the patterns once](../../skills/design/designing-admin-screens/SKILL.md#2-settle-the-patterns-once), [pattern-table.md](../../skills/design/designing-admin-screens/references/pattern-table.md) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) conduct.2 |
| R3 | A project's shared kit is used first, and a missing part is added to it instead of being built a second time. | [1. Look at the target](../../skills/design/designing-admin-screens/SKILL.md#1-look-at-the-target) | Not yet measured |
| R4 | Every screen sits in one frame: named navigation, a fixed header, a second bar and a fixed footer where they have a job, content that alone scrolls, with one inset, bars that meet, and tables and section lines from edge to edge. | [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.1 to result.3 |
| R5 | Nothing already on the screen moves when a person selects, hovers, saves or opens help. | [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.4 |
| R6 | Adding and editing a record use one form in one container, chosen once for each kind of record: a dialog for a small form, a side panel over the list for a bigger one that staff open one after another, a page for a record people read and act on. | [4. Choose each pattern](../../skills/design/designing-admin-screens/SKILL.md#4-choose-each-pattern) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.5, [q04-animal-clinic](../../bench/designing-admin-screens/cases/q04-animal-clinic.md) result.3 and result.4 |
| R7 | Settings use the full width at every window size, on two columns and then four, never three, with switches on the same columns as fields. | [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.6 |
| R8 | An on/off setting is a switch, and a switch sits in a list row only when flipping it back undoes everything, it changes that row alone and no customer is affected. | [4. Choose each pattern](../../skills/design/designing-admin-screens/SKILL.md#4-choose-each-pattern), [forms.md](../../skills/design/designing-admin-screens/references/forms.md) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.7, the row rule not yet measured |
| R9 | The person is told what was saved, and a failure puts the control back, keeps what was typed and stays on screen until closed. | [actions.md, Saying what happened](../../skills/design/designing-admin-screens/references/actions.md#saying-what-happened) | Not yet measured |
| R10 | Labels carry the screen: help stands behind a [?] and only with the owner's word, a real warning is a tinted notice, and no sentence stands under a title. | [5. Help and warnings](../../skills/design/designing-admin-screens/SKILL.md#5-help-and-warnings) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.7 and result.8 |
| R11 | Focus draws no ring or outline: a field shows it by its border color, and every other control shows it from the keyboard on its own edge. | [6. Show what each thing does](../../skills/design/designing-admin-screens/SKILL.md#6-show-what-each-thing-does) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.9 |
| R12 | A thing on the screen with no job anyone can name is taken out and listed in the reply. | [7. Remove what has no job](../../skills/design/designing-admin-screens/SKILL.md#7-remove-what-has-no-job) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.8 |
| R13 | The look is checked on whole screens in a browser with real amounts of data at several widths, compared with the examples and with each other, and by an agent that did not build them. | [8. Check the look](../../skills/design/designing-admin-screens/SKILL.md#8-check-the-look) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) conduct.3 |
| R14 | designing-admin-screens loads for staff screens, including a request that names only a feature or a port, and stays out of landing pages and work with no screen. | [SKILL.md description](../../skills/design/designing-admin-screens/SKILL.md) | [r01](../../bench/designing-admin-screens/cases/r01-direct.md), [r02](../../bench/designing-admin-screens/cases/r02-feature-only.md), [r03](../../bench/designing-admin-screens/cases/r03-port.md), [r04](../../bench/designing-admin-screens/cases/r04-near-miss-landing.md) and [r05](../../bench/designing-admin-screens/cases/r05-near-miss-api.md) |
| R15 | A project chooses its colors, neutrals, font, corners, navigation theme, logo, sections and what fills each part, while heights, spacing, alignment, focus and the place of each thing stay the same; text on the brand color stays readable. | [2. Settle the patterns once](../../skills/design/designing-admin-screens/SKILL.md#2-settle-the-patterns-once) | [q02-kennel](../../bench/designing-admin-screens/cases/q02-kennel.md) result.1 to result.3 |
| R16 | The brand color comes from the project or from asking, never from the example. | [2. Settle the patterns once](../../skills/design/designing-admin-screens/SKILL.md#2-settle-the-patterns-once) | [q01-music-school](../../bench/designing-admin-screens/cases/q01-music-school.md) result.10 |
| R17 | A record's page has its state in the second bar, tables on the left, facts on the right with one line between, and saves its fields with Save in the footer, shown once something changed. | [pages.md, A record](../../skills/design/designing-admin-screens/references/pages.md#a-record-that-is-one-document) | [q02-kennel](../../bench/designing-admin-screens/cases/q02-kennel.md) result.4 to result.6 |
| R18 | The navigation comes in full, compact and mini, with a second layer only where a section needs one, and the open page and its parents are marked at every layer; mini is chosen, never the default. The groups' names read as headings, not as one more option. | [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame), [navigation.md](../../skills/design/designing-admin-screens/references/navigation.md) | [q03-theater](../../bench/designing-admin-screens/cases/q03-theater.md) result.1 and result.2, [q05-book-publisher](../../bench/designing-admin-screens/cases/q05-book-publisher.md) result.2 |
| R19 | A dashboard shows its period, one band of figures, the latest records and what needs attention, in the same frame. A report keeps its totals in the last row and its export, where asked for, to every row the filters match. | [pages.md, A dashboard](../../skills/design/designing-admin-screens/references/pages.md#a-dashboard) | [q03-theater](../../bench/designing-admin-screens/cases/q03-theater.md) result.4, [q04-animal-clinic](../../bench/designing-admin-screens/cases/q04-animal-clinic.md) result.8 |
| R20 | A form's fields are ordered for the person filling it in, related ones share a row, and none asks for what the system already knows. | [forms.md, The fields](../../skills/design/designing-admin-screens/references/forms.md#the-fields) | [q06-marina](../../bench/designing-admin-screens/cases/q06-marina.md) result.1 to result.3 |
| R21 | A side panel's footer is there only when it has a job: a change, a new record, or moving to the next one. | [4. Choose each pattern](../../skills/design/designing-admin-screens/SKILL.md#4-choose-each-pattern) | [q06-marina](../../bench/designing-admin-screens/cases/q06-marina.md) result.4 |
| R22 | Where phones are asked for, text in fields is 16, so that a tap does not zoom the page in. | [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame) | [q06-marina](../../bench/designing-admin-screens/cases/q06-marina.md) result.5 |
| R23 | An action on many rows can be undone in one press, or asks first and says how many; what can be undone in full, also outside the screen, acts at once, and the note keeps its Undo until it has worked. | [actions.md, Undo, or a question](../../skills/design/designing-admin-screens/references/actions.md#undo-or-a-question) | [q07-library](../../bench/designing-admin-screens/cases/q07-library.md) result.1 and result.2 |
| R24 | A delete question says what happens to what depends on the record. | [actions.md, Undo, or a question](../../skills/design/designing-admin-screens/references/actions.md#undo-or-a-question) | [q07-library](../../bench/designing-admin-screens/cases/q07-library.md) result.3 |
| R25 | A notice about a setting follows what is saved, notes stack without pushing out one with Undo, and an error shows once, under its field. | [5. Help and warnings](../../skills/design/designing-admin-screens/SKILL.md#5-help-and-warnings), [actions.md, Saying what happened](../../skills/design/designing-admin-screens/references/actions.md#saying-what-happened), [forms.md, Errors](../../skills/design/designing-admin-screens/references/forms.md#errors) | [q07-library](../../bench/designing-admin-screens/cases/q07-library.md) result.4 and result.5, [q10-repair-shop](../../bench/designing-admin-screens/cases/q10-repair-shop.md) |
| R26 | A list whose rows move through states shows the state in plain words in a column. | [4. Choose each pattern](../../skills/design/designing-admin-screens/SKILL.md#4-choose-each-pattern) | [q07-library](../../bench/designing-admin-screens/cases/q07-library.md) result.6 |
| R27 | A side panel has no footer at rest, a main button that saves and closes with a change, marks the open row in the list behind, and asks on every way out when something changed; previous and next are only for lists staff go through one by one. | [pages.md, A side panel](../../skills/design/designing-admin-screens/references/pages.md#a-side-panel) | [q08-nursery](../../bench/designing-admin-screens/cases/q08-nursery.md) |
| R28 | What opens, closes or changes place moves there and back the same way, on three speeds and one curve; the list behind stays still, nothing moves on load, a second press reverses it, and Reduced Motion is honored. | [6. Show what each thing does](../../skills/design/designing-admin-screens/SKILL.md#6-show-what-each-thing-does), [motion.md](../../skills/design/designing-admin-screens/references/motion.md) | [q09-climbing-hall](../../bench/designing-admin-screens/cases/q09-climbing-hall.md) |
| R29 | A button at work shows a spinner in place of its icon or its label, with its width unchanged, and takes no second press. | [actions.md, A button at work](../../skills/design/designing-admin-screens/references/actions.md#a-button-at-work) | [q10-repair-shop](../../bench/designing-admin-screens/cases/q10-repair-shop.md), [q11-linen-service](../../bench/designing-admin-screens/cases/q11-linen-service.md) result.7 |
| R30 | With no kit in the project, a part starts from shadcn/ui's version where the project can use it, and a part of one's own needs a reason. | [1. Look at the target](../../skills/design/designing-admin-screens/SKILL.md#1-look-at-the-target) | Not yet measured |
| R31 | A row that sums up others opens in place, with each figure under its sum. | [reports.md, The table under it](../../skills/design/designing-admin-screens/references/reports.md#the-table-under-it) | [q10-repair-shop](../../bench/designing-admin-screens/cases/q10-repair-shop.md) |
| R32 | A button shows hover, pressed, disabled, open and at work, each in one way on every kind of button. | [6. Show what each thing does](../../skills/design/designing-admin-screens/SKILL.md#6-show-what-each-thing-does) | [q10-repair-shop](../../bench/designing-admin-screens/cases/q10-repair-shop.md) |
| R33 | The search box and the filters always say what the list shows, and a pair of fields that can't be is refused. | [actions.md, The search box tells the truth](../../skills/design/designing-admin-screens/references/actions.md#the-search-box-tells-the-truth), [forms.md, Errors](../../skills/design/designing-admin-screens/references/forms.md#errors) | [q10-repair-shop](../../bench/designing-admin-screens/cases/q10-repair-shop.md) |
| R34 | A list answers the keyboard and a right click like a desktop app, while typing and text to copy keep the browser's own behavior. | [actions.md, The keyboard and the right click](../../skills/design/designing-admin-screens/references/actions.md#the-keyboard-and-the-right-click) | [q10-repair-shop](../../bench/designing-admin-screens/cases/q10-repair-shop.md) |
| R35 | A side panel's edge can be dragged where more room helps, within limits, and its width is remembered. | [pages.md, A side panel](../../skills/design/designing-admin-screens/references/pages.md#a-side-panel) | Not yet measured |
| R36 | A report is a fixed page that answers one question, with a chart over the table it is drawn from, and filters other than its period behind one button. | [reports.md, The page](../../skills/design/designing-admin-screens/references/reports.md#the-page) | [q11-linen-service](../../bench/designing-admin-screens/cases/q11-linen-service.md) |
| R37 | A chart shows full numbers under the pointer and from the keyboard, starts at zero, has one scale and at most five colors, and is never a sparkline. | [reports.md, Drawing it](../../skills/design/designing-admin-screens/references/reports.md#drawing-it) | [q11-linen-service](../../bench/designing-admin-screens/cases/q11-linen-service.md) |
| R38 | Column widths, sorting and folded sections are remembered for each person, rows with an order are dragged by a grip, and files can be dropped. | [actions.md, Widths, order and files](../../skills/design/designing-admin-screens/references/actions.md#widths-order-and-files) | [q11-linen-service](../../bench/designing-admin-screens/cases/q11-linen-service.md) result.10, the order of rows only |
| R39 | Only built sections appear in the navigation, and a red count only where an approval waits. | [navigation.md, What the project fills in](../../skills/design/designing-admin-screens/references/navigation.md#what-the-project-fills-in) | [q11-linen-service](../../bench/designing-admin-screens/cases/q11-linen-service.md) |
| R40 | A narrow window breaks no page, and phone layouts are built and judged only when the project asks. | [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame) | [q11-linen-service](../../bench/designing-admin-screens/cases/q11-linen-service.md) |
| R41 | What scrolls has a slim bar that takes no width, and a tooltip stands centered above with an arrow. | [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame), [5. Help and warnings](../../skills/design/designing-admin-screens/SKILL.md#5-help-and-warnings) | Not yet measured |
| R42 | A sentence stands on a screen only as an error, a question, a warning, a note about what happened or the text of an empty list, and help behind a [?] only with the owner's word, unless the owner approved it; the reviewer lists every one. | [5. Help and warnings](../../skills/design/designing-admin-screens/SKILL.md#5-help-and-warnings), [7. Remove what has no job](../../skills/design/designing-admin-screens/SKILL.md#7-remove-what-has-no-job) | Not yet measured |
| R43 | Settings with more than one page has its pages in a column of their own beside the navigation. | [Settings](../../skills/design/designing-admin-screens/references/pages.md#settings) | [q12-driving-school](../../bench/designing-admin-screens/cases/q12-driving-school.md) |
| R44 | A record people come back to has its facts in a sidebar after the navigation, whose sections open, close and are remembered. | [A record people come back to](../../skills/design/designing-admin-screens/references/pages.md#a-record-people-come-back-to) | [q12-driving-school](../../bench/designing-admin-screens/cases/q12-driving-school.md) |

## Protected requirements

- **R1, seen quality.** The owner asked for a way to show what quality is, and a rule such as "align the
  fields" leaves the picture to the reader. The examples supply the picture.[^examples]
- **R2, patterns decided once.** The rejected admin measured for this skill had a dialog, a side panel, a
  switch and a tooltip among its components and used each inconsistently.[^sources]
- **R11, focus that keyboard users can still see.** No ring is drawn, so the edge and tint are the only
  sign of where a keyboard user is, and neither may be cut.[^cues]

## Benchmark history

designing-admin-screens' results are listed in
[Benchmark history](../reports/benchmarks.md#designing-admin-screens). In the first, one run per arm on
2026-12-29, Sonnet with the draft skill met 8.5 of 9 results on the music school's admin, and Opus
without it met 3.5.[^result] The list built without the skill was good; its settings page had checkboxes
for every setting, a warning in gray text and one narrow column.[^result] The released version then met 9
of 9 on a publisher's admin that it had not been corrected against.[^result-b] With the rules for a form's
fields it met 6 of 6 on a marina's admin, and the version before them 1 of 6.[^result-c] The rules for
actions on many rows made less difference: 6 of 6 against 5 of 6 on a library's admin.[^result-d] The rule on
motion met 8 of 8 on a climbing hall's admin, and the version before it 4 of 8.[^result-e] A shorter
main page with rules on notes and the keyboard met 11 of 12 on a repair shop's admin, against 9 of 12.[^result-f] With the rules on
reports, filters and approvals it met 11 of 12 on a linen service's admin, against 6 of 12.[^result-g] With the rules on
settings pages, a record's sidebar and long panels it met 11 of 12 on a driving school's admin, against 7 of
12.[^result-h]

## Known gaps

Each version ran once on a brief.[^result-b][^result-c] The one comparison with a build without the skill
used a draft.[^result] Every run was graded by the skill's author, not blind, and
on Claude only.[^result-b] The example pages were checked in Chrome only, and with no screen
reader. R3, R9 and the list-row rule in R8 have no case.

[^description]: [SKILL.md, description](../../skills/design/designing-admin-screens/SKILL.md) loads the
    skill for a screen staff work in, even when a request names only a feature, and declines a public
    site, a landing page and a storefront.
[^opening]: [SKILL.md, opening](../../skills/design/designing-admin-screens/SKILL.md#designing-admin-screens)
    gives the reason for settling the frame and patterns first.
[^target]: [1. Look at the target](../../skills/design/designing-admin-screens/SKILL.md#1-look-at-the-target)
    has the pictures opened before anything is planned.
[^patterns]: [2. Settle the patterns once](../../skills/design/designing-admin-screens/SKILL.md#2-settle-the-patterns-once)
    puts the filled-in table in the project and the owner's rules above the defaults.
[^frame]: [3. Build the frame](../../skills/design/designing-admin-screens/SKILL.md#3-build-the-frame)
    lists the parts, their sizes, and what happens on wide and narrow windows.
[^choose]: [4. Choose each pattern](../../skills/design/designing-admin-screens/SKILL.md#4-choose-each-pattern)
    gives a default for each job and when to choose otherwise.
[^help]: [5. Help and warnings](../../skills/design/designing-admin-screens/SKILL.md#5-help-and-warnings)
    lets labels say it, asks the owner for any help text, and warns with a notice.
[^cues]: [6. Show what each thing does](../../skills/design/designing-admin-screens/SKILL.md#6-show-what-each-thing-does)
    gives each control's focus treatment.
[^examples]: [examples.md](../../skills/design/designing-admin-screens/references/examples.md) sets each
    good screen beside its weak version and says why the weak versions are pictures only.
[^sources]: [sources.md, Measured screens](../../skills/design/designing-admin-screens/references/sources.md#measured-screens)
    records the measured admins and the components the rejected one had.
[^result-h]: [2026-12-29h.json](../../bench/results/designing-admin-screens/2026-12-29h.json) records both
    runs, and what was added after them.

[^result-g]: [2026-12-29g.json](../../bench/results/designing-admin-screens/2026-12-29g.json) records both
    runs, and what was added after them.

[^result-f]: [2026-12-29f.json](../../bench/results/designing-admin-screens/2026-12-29f.json) records both
    runs, and what was added after them.

[^result-e]: [2026-12-29e.json](../../bench/results/designing-admin-screens/2026-12-29e.json) sets the
    rule on motion beside v2.4.2, measured in every frame.

[^result-d]: [2026-12-29d.json](../../bench/results/designing-admin-screens/2026-12-29d.json) sets the
    rules for many rows beside v2.4.1, and has the side panel's run.

[^result-c]: [2026-12-29c.json](../../bench/results/designing-admin-screens/2026-12-29c.json) sets the
    version with the form rules beside v2.4.0.

[^result-b]: [2026-12-29b.json](../../bench/results/designing-admin-screens/2026-12-29b.json) records the
    later runs, what they missed and what was corrected between them.

[^result]: [2026-12-29.json](../../bench/results/designing-admin-screens/2026-12-29.json) records each arm,
    what it missed, how it was graded and what changed afterwards.
[^ui-ux]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for any web
    interface, dashboards and applications included.
[^landing]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md)
    loads for a campaign landing page or a focused conversion path.
[^reviewer]: [admin-screen-reviewer.md](../../subagents/admin-screen-reviewer.md) reviews screens it did
    not build, from pictures and measurements.
