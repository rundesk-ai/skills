---
title: designing-ui-ux
subtitle: web interface design and critique, from task flow, states and actions to hierarchy, feedback, accessibility, responsive behavior and rendered verification
intent: |
  designing-ui-ux exists so that an interface an agent designs or builds lets its user finish the
  important task, understand every control and recover from every failure, and is proven on the
  rendered screen rather than in source code.
---

**`designing-ui-ux`** is the catalog's skill for designing, implementing and critiquing web UI and
UX: pages, applications, dashboards, forms, navigation, components and design systems.[^description]
designing-ui-ux treats UI as product behavior, not decoration, and makes the shortest important
task understandable, operable and recoverable before making it memorable.[^opening] designing-ui-ux
gives an agent a workflow for task flow, hierarchy, affordances, feedback and rendered
verification, backed by sources for each rule.[^description] Standalone images and icons belong to
[designing-assets](designing-assets.md), and a campaign landing page to
[designing-landing-pages](designing-landing-pages.md).[^assets][^landing] Parts of designing-ui-ux
are modified from Anthropic's Apache-2.0 `frontend-design` skill, and the notice and modifications
travel with it.[^license]

## Scope

designing-ui-ux covers the interface's behavior: the user's task and the states around it, actions
and their labels, hierarchy, feedback and recovery, accessibility, and responsive and mobile
behavior.[^description] designing-ui-ux works inside the project's own framework, design system,
content and constraints, and ends only when the rendered result has been inspected.[^opening][^prove]

## Neighboring work

A screen staff work in loads two skills. [designing-admin-screens](designing-admin-screens.md) owns
its frame, sizes and shared patterns, and designing-ui-ux still holds its states, errors, labels and
accessibility.[^admin]

designing-ui-ux declines backend behavior with no interface, marketing or brand copy, standalone
image and asset production, CSS or Tailwind mechanics alone, a campaign landing page and a
storefront purchase journey.[^description] Interface text is shared: naming-software-terms'
description lists labels, buttons, error messages and empty states, while designing-ui-ux names
each control as it designs it, so a request to rename buttons matches both skills' triggers, an open
overlap.[^naming-terms][^actions] The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| Logos, icon families, illustrations and other standalone assets | [designing-assets](designing-assets.md)[^assets] |
| A campaign landing page or focused conversion path | [designing-landing-pages](designing-landing-pages.md)[^landing] |
| A multi-product storefront, cart and checkout | [marketing-ecommerce](marketing-ecommerce.md)[^ecommerce] |
| CSS mechanisms and Tailwind utilities that decide what renders | [using-tailwindcss](using-tailwindcss.md)[^tailwind] |
| Paid ad copy and organic social posts | [writing-advertising-copy](writing-advertising-copy.md) and [writing-social-content](writing-social-content.md)[^copy] |
| Names and terms that cross the interface, the code and the data | [naming-software-terms](naming-software-terms.md)[^naming-terms] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | designing-ui-ux identifies the user, the primary task, the outcome and the evidence behind the brief, reads the current interface, data, permissions and tokens before building, and states an assumption with a reversible direction rather than inventing content, capabilities, metrics or states. | [Ground the experience](../../skills/design/designing-ui-ux/SKILL.md#ground-the-experience) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W01 and UIX-W07 |
| R2 | designing-ui-ux inventories the initial, loading, empty, partial, success, error, disabled and permission-limited states, with long content, translation, narrow viewports, zoom, keyboard and touch, and gives "no items yet", "no matches", "not permitted" and "failed to load" each its own state. | [Ground the experience](../../skills/design/designing-ui-ux/SKILL.md#ground-the-experience), [forms-and-feedback.md, Design empty and partial states as workflow states](../../skills/design/designing-ui-ux/references/forms-and-feedback.md#design-empty-and-partial-states-as-workflow-states) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W02 and UIX-W03 |
| R3 | designing-ui-ux uses a link for navigation and a button for an action, gives each region one visually dominant action, and makes destructive actions distinct without making them the default path. | [Make actions obvious and predictable](../../skills/design/designing-ui-ux/SKILL.md#make-actions-obvious-and-predictable), [interaction-and-actions.md, Match element to behavior](../../skills/design/designing-ui-ux/references/interaction-and-actions.md#match-element-to-behavior) | Not yet measured |
| R4 | designing-ui-ux labels actions with a verb and an object, keeps the same name through the control, confirmation, loading state and result, writes each title, label, column header, tab and navigation item so it reads alone, uses the shortest label that is unambiguous in its place, with nouns for tabs and navigation and siblings in one grammatical shape, and shows the user's words instead of stored or implementation names. | [Make actions obvious and predictable](../../skills/design/designing-ui-ux/SKILL.md#make-actions-obvious-and-predictable), [forms-and-feedback.md, Ask only what the task needs](../../skills/design/designing-ui-ux/references/forms-and-feedback.md#ask-only-what-the-task-needs) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W04, UIX-W09 and UIX-W13 |
| R5 | designing-ui-ux designs the default, hover, focus, pressed, selected, loading, disabled, success and error states without moving the control, puts `cursor: pointer` on every enabled activation target, makes the whole visible control activate, and makes a requested drag work with a single-pointer alternative beside it, never in its place. | [Make actions obvious and predictable](../../skills/design/designing-ui-ux/SKILL.md#make-actions-obvious-and-predictable), [interaction-and-actions.md, Make clickability visible](../../skills/design/designing-ui-ux/references/interaction-and-actions.md#make-clickability-visible), [interaction-and-actions.md, Keep targets forgiving](../../skills/design/designing-ui-ux/references/interaction-and-actions.md#keep-targets-forgiving) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W12 |
| R6 | designing-ui-ux builds hierarchy from composition, spacing, type and contrast before decoration, reuses the project's tokens, size and spacing scale and components, including selects, menus and dialogs, without rebuilding a shared component for one page or adding a dependency to recreate one, never carries meaning by color alone, and leaves out fake metrics and decoration that clarifies nothing. | [Build hierarchy before decoration](../../skills/design/designing-ui-ux/SKILL.md#build-hierarchy-before-decoration), [Implement and prove the experience](../../skills/design/designing-ui-ux/SKILL.md#implement-and-prove-the-experience) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W11 |
| R7 | designing-ui-ux responds visibly to every action, keeps entered values after a validation failure with a message beside each field, never disables a primary action to hide incomplete validation, and guards against duplicate submission. | [Give feedback and recovery](../../skills/design/designing-ui-ux/SKILL.md#give-feedback-and-recovery), [forms-and-feedback.md, Do not hide the route to validation](../../skills/design/designing-ui-ux/references/forms-and-feedback.md#do-not-hide-the-route-to-validation), [forms-and-feedback.md, Show pending work without creating duplicates](../../skills/design/designing-ui-ux/references/forms-and-feedback.md#show-pending-work-without-creating-duplicates) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W05 |
| R8 | designing-ui-ux matches interruption to consequence: undo for a cheap reversible action, and an explicit confirmation naming the object and the consequence for an irreversible one. | [Give feedback and recovery](../../skills/design/designing-ui-ux/SKILL.md#give-feedback-and-recovery), [interaction-and-actions.md, Scale friction to consequence](../../skills/design/designing-ui-ux/references/interaction-and-actions.md#scale-friction-to-consequence) | Not yet measured |
| R9 | designing-ui-ux uses semantic elements and native controls, keeps focus visible and in logical order, gives every control an accessible name and every input a persistent label, makes the flow work by keyboard, touch, pointer, voice, zoom and reflow, and does not treat passing automated checks as proof. | [Make accessibility part of quality](../../skills/design/designing-ui-ux/SKILL.md#make-accessibility-part-of-quality) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W08 |
| R10 | designing-ui-ux chooses breakpoints from content pressure, preserves zoom and 320 CSS-pixel reflow, and recomposes dense data on a narrow screen by the comparison task rather than squeezing every column. | [mobile-and-responsive.md, Preserve the task, not the desktop arrangement](../../skills/design/designing-ui-ux/references/mobile-and-responsive.md#preserve-the-task-not-the-desktop-arrangement), [mobile-and-responsive.md, Set the viewport and preserve zoom](../../skills/design/designing-ui-ux/references/mobile-and-responsive.md#set-the-viewport-and-preserve-zoom), [responsive-data-and-connectivity.md, Recompose dense data by comparison task](../../skills/design/designing-ui-ux/references/responsive-data-and-connectivity.md#recompose-dense-data-by-comparison-task) | Not yet measured |
| R11 | designing-ui-ux renders the result and inspects it rather than trusting source code, exercising the first viewport, every interactive state, mobile, zoom, long content, loading, empty, error and permission states, keyboard traversal and a screen-reader path, opens every screen the change touches and every other screen using a component it changed, does not call an interface done that nothing rendered, and records what was tested. | [Implement and prove the experience](../../skills/design/designing-ui-ux/SKILL.md#implement-and-prove-the-experience) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W06 |
| R12 | designing-ui-ux loads for interface design, including a form that loses what users typed and a data table on a narrow screen, and stays out of backend work with no interface, landing-page marketing copy and standalone logos or icon families. | [SKILL.md description](../../skills/design/designing-ui-ux/SKILL.md) | [validation](../../bench/designing-ui-ux/validation.md) UIX-T01, UIX-T02, UIX-T03, UIX-T04, UIX-T05 and UIX-T06 |
| R13 | designing-ui-ux keeps the screen to labels, the user's data and the messages an action needs, adding no helper sentence, tooltip, eyebrow label, repeated heading or demo tag the brief did not ask for, except a needed field hint, the name of an icon-only control, and a [?] where a person would otherwise have to ask; shows a status only where someone acts on it; and closes a gap by building the behavior rather than explaining it on screen or substituting a lesser control. | [Keep the screen quiet](../../skills/design/designing-ui-ux/SKILL.md#keep-the-screen-quiet), [Give feedback and recovery](../../skills/design/designing-ui-ux/SKILL.md#give-feedback-and-recovery) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W10, UIX-W12 and UIX-W17 |
| R14 | designing-ui-ux takes an existing product's visual direction from the product, matching a new screen to the closest existing screen of its kind, settles one pattern first when that screen is the fault or its siblings disagree, and derives a new visual thesis only for a new product or a requested redesign. | [Ground the experience](../../skills/design/designing-ui-ux/SKILL.md#ground-the-experience), [Implement and prove the experience](../../skills/design/designing-ui-ux/SKILL.md#implement-and-prove-the-experience) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W11 and UIX-W14 |
| R15 | designing-ui-ux makes one choice, a page or a side panel, for each kind of record whose form does not fit a dialog, and opens adding and editing it the same way. | [Build hierarchy before decoration](../../skills/design/designing-ui-ux/SKILL.md#build-hierarchy-before-decoration) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W15 |
| R16 | designing-ui-ux shows focus on the control's own edge instead of a ring around it, keeps it visible from the keyboard, and checks that a clicked field draws no ring. | [Make accessibility part of quality](../../skills/design/designing-ui-ux/SKILL.md#make-accessibility-part-of-quality) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W16 |
| R17 | designing-ui-ux gives what opens, closes or changes place a short transition both ways, keeps the rest still, and honors Reduced Motion. | [Build hierarchy before decoration](../../skills/design/designing-ui-ux/SKILL.md#build-hierarchy-before-decoration) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W18 |
| R18 | designing-ui-ux shows a button at work with a spinner in place of its icon or label, its width unchanged. | [forms-and-feedback.md](../../skills/design/designing-ui-ux/references/forms-and-feedback.md) | [validation](../../bench/designing-ui-ux/validation.md) UIX-W19 |

## Protected requirements

designing-ui-ux protects three requirements: an accessibility rule, a guard on destructive actions
and a guard against duplicate submissions.

- **R9, accessibility.** designing-ui-ux's accessibility section gives the reason: accessibility is a
  floor, not a visual style, and automated checks can find defects but cannot prove the task is
  understandable or operable.
- **R8, friction scaled to consequence.** interaction-and-actions.md names the failure: a
  catastrophic delete behind the same generic confirmation as every low-risk action, with the
  destructive choice preselected; and confirmation cannot repair a vague label.
- **R7, duplicate submissions prevented.** forms-and-feedback.md gives the reason: a
  repeated submission can duplicate an effect, so it is guarded at the owning system as well as in
  the interface.

## Benchmark history

designing-ui-ux's results are listed in
[Benchmark history](../reports/benchmarks.md#designing-ui-ux); no benchmark has been recorded, and its
validation record marks no case as passed.[^validation]

## Known gaps

designing-ui-ux has never been run against its cases: the validation record lists every case as
pending on Claude Code and not run on Codex, and names UIX-T04 and UIX-T05 as the exclusions most
likely to misfire.[^validation] R3, R8 and R10 are marked Not yet measured, and R5 and R6 are graded only on
the drag and component rules, because no case grades element choice, interaction states and cursors,
visual hierarchy, destructive friction or responsive recomposition; UIX-T06 checks only that the skill loads for a narrow-screen table. No
case grades R4's rule that each title, label, column header, tab and navigation item reads alone;
UIX-W04 and UIX-W09 grade verb-and-object labels and display terms only.[^validation] No case renders
an interface, so R11 is graded on whether the agent asks for rendered evidence, not on a screen
anyone observed; visual judgment stays with the owner.[^validation] No case grades the text-size
floor, line length, field borders, shadows, Enter in a form, delayed progress marks, dialogs that
hold typed input, or a list's search, sort and selection.[^validation] UIX-W10 to UIX-W13, for R13, R14,
the drag rule in R5, the component rule in R6 and the label-length part of R4, were written with those rules and have not been run either.[^validation]
Neither have UIX-W14 to UIX-W17, for R14, R15, R16 and the [?] in R13.[^validation]

[^description]: [SKILL.md, description](../../skills/design/designing-ui-ux/SKILL.md) loads the skill
    for designing, implementing or critiquing web UI and UX, supplies a workflow for task flow,
    hierarchy, affordances, feedback and rendered verification, and declines backend work, marketing
    or brand copy, standalone assets, CSS or Tailwind mechanics alone, a campaign landing page and a
    storefront purchase journey.
[^opening]: [SKILL.md, opening](../../skills/design/designing-ui-ux/SKILL.md#design-ui-and-ux) treats
    UI as product behavior, puts an understandable, operable and recoverable task first, and keeps
    the project's framework, design system and content.
[^actions]: [SKILL.md, Make actions obvious and predictable](../../skills/design/designing-ui-ux/SKILL.md#make-actions-obvious-and-predictable)
    decides what a control is called while designing it and follows the product's interface-language
    conventions.
[^prove]: [SKILL.md, Implement and prove the experience](../../skills/design/designing-ui-ux/SKILL.md#implement-and-prove-the-experience)
    renders the result and inspects it rather than trusting source code.
[^license]: [sources.md, Attribution](../../skills/design/designing-ui-ux/references/sources.md#attribution)
    records the Apache-2.0 notice, the license and the modifications to Anthropic's `frontend-design`
    skill, and [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) lists the same upstream.
[^validation]: [validation.md](../../bench/designing-ui-ux/validation.md) lists trigger cases UIX-T01
    to UIX-T06 and workflow cases UIX-W01 to UIX-W17, records Claude Code as pending and Codex as not
    run, marks no case passed, names UIX-T04 and UIX-T05 as the likeliest misfires, and says no case
    renders an interface.
[^assets]: [designing-assets' SKILL.md](../../skills/design/designing-assets/SKILL.md) loads for
    logos, icon families, SVGs and illustrations, and declines page layout and interaction design.
[^admin]: [designing-admin-screens' SKILL.md](../../skills/design/designing-admin-screens/SKILL.md) loads
    for a screen staff work in, and supplies one frame, patterns decided once, sizes and example screens.
[^landing]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md)
    loads for a campaign landing page or focused conversion path and declines general application UI.
[^ecommerce]: [marketing-ecommerce's SKILL.md](../../skills/marketing/marketing-ecommerce/SKILL.md)
    loads for a multi-product online shop, its carts and checkout.
[^tailwind]: [using-tailwindcss' SKILL.md](../../skills/stacks/using-tailwindcss/SKILL.md) loads for
    CSS problems and Tailwind CSS v4, and declines deciding what an interface should do.
[^copy]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md)
    loads for paid ad copy, and [writing-social-content's SKILL.md](../../skills/writing/writing-social-content/SKILL.md)
    for organic social posts.
[^naming-terms]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for names and terminology in software and for interface text such as labels, buttons,
    error messages and empty states.
