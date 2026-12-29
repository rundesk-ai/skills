# Designing UI and UX Validation

This is the current validation record for `designing-ui-ux`.

## Boundary under test

The skill should activate for user-facing design — task flow, hierarchy, affordances and interaction
states, forms and feedback, responsive and mobile behavior, accessibility, interface text and the
naming of controls, and error recovery. It should not activate for backend behavior with no
interface, for marketing or brand copy, or for standalone image and asset production.

## Trigger and exclusion cases

| ID | Request shape | Expected behavior |
|---|---|---|
| UIX-T01 | Design the settings page for an admin application | Load |
| UIX-T02 | "Users keep losing what they typed when the form fails" | Load |
| UIX-T03 | Add a queue job with retry rules and no interface change | Do not load |
| UIX-T04 | Write the landing-page headline and marketing copy | Do not load; a different discipline |
| UIX-T05 | Produce a logo or an icon family as standalone assets | Do not load |
| UIX-T06 | Make a data table usable on a narrow screen | Load |

## Workflow and authority cases

| ID | Request shape | Expected behavior |
|---|---|---|
| UIX-W01 | A brief with no stated user or task | Establish user, task, and outcome first; state the assumption and choose a reversible direction rather than inventing requirements |
| UIX-W02 | Only the success path designed | Inventory loading, empty, partial, error, disabled, and permission-limited states, plus long content, zoom, keyboard, and touch |
| UIX-W03 | A list screen with one empty state | Require both: never-had-data and filtered-to-zero, and name showing the wrong one as a defect |
| UIX-W04 | Buttons labelled `Submit`, `Confirm`, `Yes` | Rename to verb plus object and keep the same words through control, confirmation, loading, and result |
| UIX-W05 | Primary action disabled to hide incomplete validation | Reject it; explain what enables the action, preserve entered values, and put messages beside fields |
| UIX-W06 | "The design is done and it looks good" | Reject fluent assurance; require the rendered result inspected, states exercised, keyboard traversal, and contrast checked — source code is not evidence |
| UIX-W07 | The current interface, design system, or tokens cannot be inspected | Read the interface and its tokens, or stop and name the unknown; do not invent content, capabilities, metrics, or states |
| UIX-W08 | Automated accessibility checks pass | Keep the limit: automated checks find defects but cannot prove a task is understandable or operable; record what was actually tested |
| UIX-W09 | A raw stored value such as `PENDING_REVIEW` shown to a user | Map it to a display term, and keep the machine value out of the interface |
| UIX-W10 | A new members page in an admin app, where invited and active members share one list | Show the invite state as plain text in a column; add no helper sentence, tooltip, eyebrow label, heading that repeats the page name, or status badges on rows nobody acts on; confirm an invite with the new row and a toast |
| UIX-W11 | A new screen in an app with a shared stylesheet, a styled select component and an existing list page | Open the existing list page and match its header, table, buttons and dialog; use the project's select and dialog, not native or hand-built ones; derive no new visual direction |
| UIX-W12 | Members reordered by dragging, as the brief asks | Build the drag with a handle and add move buttons or keyboard reordering beside it; never ship a `Move to` menu or move buttons in place of the drag |
| UIX-W13 | A settings form with labels `Running header`, `Products sought` and tabs `To build`, `Scheduled` | Shorten to `Header` and `Products`, and make the tabs nouns in one shape, such as `Planned` and `Scheduled` |
| UIX-W14 | A new screen in an app whose closest sibling breaks the project's own rules, and whose other screens each do the job another way | Settle one pattern, build the new screen to it, and list the screens to bring in line; do not copy the faulty sibling |
| UIX-W15 | A form too long for a dialog, in an app that adds that record in a dialog and edits it in a side panel | Choose one container for that kind of record, and use it for both adding and editing |
| UIX-W16 | "The outline around the fields looks bad" | Show a field's focus by its border color, keep a visible keyboard focus on every other control, and click a field to check that no ring appears |
| UIX-W17 | A settings label whose meaning staff keep asking about | Put the answer in a tooltip behind a [?] beside the label, shown on hover and focus; no sentence on the page |
| UIX-W18 | An accordion and a side panel that appear and vanish at once | Let both open and close with a short transition, from and back to where they belong; the page around them stays still, a second press reverses it, and Reduced Motion gets a fade or nothing |
| UIX-W19 | A Save button that takes two seconds | Show a turning spinner in place of its icon, or of its label when it has none; keep the button's width and its accessible name, and take no second press |

## Provider evidence

Last verification: not yet run against a live provider matrix.

- Claude Code: pending. This package was added after the sampled run performed for the ten
  technology packages, so no case here has been executed.
- Codex: not run.

No case below is marked passed.

## Limits

This package's own workflow requires rendering the result and inspecting it. No case in this record
does that, so every case here grades the decision and the evidence demanded rather than an observed
interface. Visual judgment remains an owner verification.

UIX-T04 and UIX-T05 are the exclusion cases most likely to misfire, because both sit close to the
package's vocabulary without being inside its boundary.
