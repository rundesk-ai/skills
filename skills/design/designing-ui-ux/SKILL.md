---
name: designing-ui-ux
description: Use when designing, implementing, or critiquing web UI and UX, including pages, applications, dashboards, forms, navigation, components, design systems, responsive and mobile behavior, interaction and focus states, accessibility, error recovery, usability, or visual polish. It supplies an evidence-backed workflow for task flow, hierarchy, affordances, feedback, and rendered verification. Do not use for backend behavior with no interface, for marketing or brand copy, for standalone image and asset production, for CSS or Tailwind mechanics alone, for a campaign landing page, or for a storefront purchase journey.
---

# Design UI and UX

Treat UI as product behavior, not decoration. Make the shortest important task understandable,
operable, and recoverable before making it memorable. Preserve the project's framework, design
system, content, and constraints.

## Ground the experience

Before implementation:

1. Identify the user, their primary task, the page or flow's outcome, and evidence behind the brief.
2. Read the current interface and trace the real data, permissions, navigation, terminology, and
   tests. Do not invent content, capabilities, metrics, or states.
3. Map the shortest successful path and the decisions, interruptions, and recovery points along it.
4. Inventory initial, loading, empty, partial, success, error, disabled, and permission-limited
   states. Include long content, translation, narrow viewports, zoom, keyboard, and touch.
5. In an existing product, take the visual direction from the product: open the closest existing
   screen of the same kind and match its components, spacing, type, and layout, because a screen
   that looks different from its siblings reads as broken or bolted on. When that screen is itself
   the fault, or its siblings disagree, settle one pattern first and list the screens to bring in line.
6. For a new product, or a redesign the brief asks for, derive a visual thesis from the subject's
   real language, materials, artifacts, and environment. Turn it into typography roles, palette
   roles, composition, density, imagery, and motion choices. When appropriate, choose one signature
   element; let everything else support the task.

When evidence is missing, state the assumption and choose a reversible direction. Do not turn a
personal preference or current aesthetic trend into a user requirement.

## Make actions obvious and predictable

- Use a link for navigation and a button for an action. Give non-submit buttons an explicit
  `type="button"`; a button inside a form otherwise submits by default.
- Give each region one visually dominant action. Lower the emphasis of secondary actions and make
  destructive actions distinct without making them the default path.
- Label actions with specific verbs and objects: `Save changes`, not `Submit`; `Delete project`, not
  `Yes`. Keep the same name through the control, confirmation, loading state, and result.
- Design default, hover, keyboard-focus, pressed, selected, loading, disabled, success, and error
  states without moving the control or hiding its label unexpectedly.
- Make enabled click or tap targets look interactive before hover. Use control shape, label,
  contrast, placement, state changes, and cursor together.
- Apply `cursor: pointer` to every enabled activation target, as specified in
  [interaction-and-actions.md](references/interaction-and-actions.md#make-clickability-visible).
- Make the entire visible control activate the action. Use generous hit areas, and never hide
  required behavior behind hover.
- When the task calls for dragging, make the drag work, then add a single-pointer alternative beside
  it, such as move buttons or keyboard shortcuts. The alternative supplements the drag and never
  replaces it.

Decide what a control is called while designing it, not in a copy pass afterwards: a control the
user cannot name is usually one whose behavior is not decided. Follow the product's interface-
language conventions for titles, labels, column headers, empty states, errors, and confirmations.
Each title, label, column header, tab and navigation item makes sense read alone, because a
scanning user reads little else: it names its subject, with no pronoun whose noun is elsewhere
(`What it does` becomes `Description`) and no riddle the screen has to decode. Use the shortest
label that is unambiguous in its place: one or two words for a navigation item, tab, column, or
field, a noun for a tab or navigation item, and the same grammatical shape for every sibling. Drop a
qualifier the screen already supplies: `Header`, not `Running header`.

Read [interaction-and-actions.md](references/interaction-and-actions.md) when building or reviewing
buttons, links, clickable cards, menus, dialogs, icon controls, destructive actions, cursor behavior,
pointer and keyboard states, touch targets, gestures, or mixed-input behavior.

## Build hierarchy before decoration

- Establish task order with composition, alignment, spacing, type, contrast, scale, and imagery.
- Make the visual thesis critiqueable: name what each type role, color role, layout move, and motion
  communicates. Do not substitute a font-and-color list for a direction tied to the subject.
- Reuse project tokens for color, type, spacing, radius, borders, elevation, and motion, and keep
  to the project's one size and spacing scale. Extend a shared primitive only when the behavior is
  genuinely shared.
- Build every control from the project's own components, including selects, menus, dialogs, and
  date pickers. Never rebuild a shared component for one page; fall back to the native element only
  when the project has no component for it, because an unstyled native control stands out on a
  styled screen.
- Keep an action in the same place on every step of a flow. Keep a dialog's body short enough to fit
  a laptop window without scrolling. Move a form that does not fit to a page or a side panel.
  Make one choice for each kind of record, and open adding and editing it the same way.
- On a list or dashboard, show the content first, and open filters and secondary detail on demand.
- Use color to reinforce hierarchy and state, never as the only carrier of meaning. Do not rely on
  size alone for heading hierarchy.
- Set text a person reads at 14 CSS pixels or larger, and keep smaller sizes for marks such as
  counts and badges. Cap running text at about 60 to 75 characters a line.
- Divide surfaces with a border, and keep a shadow for what floats over the page, such as a menu or
  a dialog, so a shadow always means "above".
- Use cards only when grouping or interaction needs a card. Avoid nested rounded panels, colored
  side borders or accent rails on cards and callouts, default dashboard mosaics, fake metrics,
  ornamental icon rows, and decorative gradients that dilute the primary task.
- Let structure encode real meaning: numbering for order, dividers for grouping, and motion for
  continuity or state change.
- Give what opens, closes or changes place a short transition, out as well as in: 120 to 250 ms with
  `ease`, from where it belongs and back. Keep everything else still, move nothing when a page loads,
  let a second press turn it around at once, and use a fade or nothing under Reduced Motion.
- Spend boldness in one place. Remove any decoration that does not clarify content, brand, state, or
  action.

Make aesthetic choices from the subject and audience. A familiar style is valid when it fits; it is
weak when it appears only because no decision was made.

## Keep the screen quiet

People scan a screen rather than read it, so every line that is not the content
competes with the content.

- Put on screen the labels, the user's data, and the messages an action needs, such as an error.
  Add no helper sentence, tooltip, eyebrow label above a title, heading that repeats its tab or page
  name, `Coming soon`, or `Sample` or `Demo` tag unless the brief asks for it. Three exceptions hold:
  a field hint most people filling the field need, a tooltip that names an icon-only control, and a
  [?] beside a label where a person would otherwise have to ask someone.
- Show a status only where someone acts on it, as plain text in a table column or beside the action
  it calls for. Keep badges, chips, and status pills off cards and list rows that nobody acts on.
- Close a gap instead of explaining it. Build the missing behavior rather than shipping a disabled
  control with a tooltip or a caveat line.
- Report a gap you cannot close in your reply to the person, not on the screen.

## Give feedback and recovery

- Respond visibly to every action. Keep the initiating control and affected content understandable
  while work is pending, then show the stored result or a specific recovery path.
- Do not disable a primary action merely to conceal incomplete validation; read
  [forms-and-feedback.md](references/forms-and-feedback.md) for disabled, pending, and duplicate
  submission behavior.
- Preserve entered values after validation failure. Put a specific message beside each field and,
  for longer forms, provide a linked summary and deliberate focus placement.
- Match interruption to consequence. Prefer undo for cheap reversible actions; require explicit
  confirmation for irreversible or high-impact actions and name the object and consequence.
- Confirm completion, not just receipt of a click: show the stored result in place, such as the new
  row in its table, with a short toast naming what changed. Add a line on what happens next only
  when something happens that the user cannot see, such as an email sent to an invitee, and keep a
  receipt for a consequential transaction.
- Keep the window responsive while slow work runs, so a long export or import never looks frozen.

Read [forms-and-feedback.md](references/forms-and-feedback.md) when designing forms, validation,
loading and submission behavior, notifications, confirmations, empty states, or error recovery.

Read [mobile-and-responsive.md](references/mobile-and-responsive.md) for responsive layout, reflow,
zoom, safe areas, dynamic viewport height, or real-device verification. Read
[mobile-input-and-navigation.md](references/mobile-input-and-navigation.md) for on-screen keyboards,
mobile forms, hidden or fixed navigation, and action reach. Read
[responsive-data-and-connectivity.md](references/responsive-data-and-connectivity.md) for narrow-screen
tables, dense data, a list's search, sort, and selection, slow or interrupted requests, and offline
transitions.

## Make accessibility part of quality

- Prefer semantic elements and native controls; add ARIA only for semantics HTML cannot express.
- Preserve logical heading, reading, and focus order. Keep focus visible and unobscured, and return
  it to a sensible location after dialogs or removed content.
- Show focus on the control's own edge, such as a field's border color, not as a ring around it. Click
  a field to check: a clicked text field matches `:focus-visible`, so a shared ring appears there too.
- Give every control an accessible name and every input a persistent label. Add instructions for
  required formats and programmatically associated errors when needed.
- Make the complete flow work by keyboard, touch, pointer, voice, zoom, and reflow. Do not infer a
  user's input method from viewport width.
- Verify text, control, focus, and status contrast; never encode meaning with color alone. Draw a
  field's border darker than a plain divider, so an empty field can be found by its edge. WCAG asks for
  3:1 against the background; a softer border is the owner's choice to make, and then hover, focus and
  errors must stay strong.
- Provide text alternatives for meaningful images, empty alternatives for decoration, live status
  announcements where needed, and reduced-motion behavior.
- Use practical touch targets above the WCAG minimum when space permits; dense layouts still need
  sufficient size or separation to prevent adjacent activation.

Accessibility is a floor, not a visual style. Automated checks can find defects but cannot prove the
task is understandable or operable.

## Implement and prove the experience

Use real or representative content with realistic lengths. Build responsive behavior from content
pressure rather than arbitrary device names. Do not add a dependency or replace the design system to
recreate a primitive the project already has.

Render the result and inspect it rather than trusting source code. Open every screen the change
touches, and every other screen that uses a component it changed, with real or realistic data:
passing tests and compiling code do not show overlap, misalignment, or clipping. When nothing can
render, say so in the report and do not call the interface done. Verify:

1. The first viewport communicates purpose, hierarchy, current state, and the primary action.
2. Every interactive element exposes its purpose, enabled state, hover or pointer cue, visible focus,
   keyboard behavior, pressed feedback, and result.
3. Mobile, desktop, zoomed, long-content, loading, empty, error, and permission states preserve task
   order without clipping, overflow, layout shift, or dead ends.
4. Forms retain input, identify errors, focus the right place, prevent duplicate effects, and confirm
   the stored outcome.
5. Destructive actions provide recovery or consequence-appropriate confirmation.
6. Automated accessibility checks, keyboard traversal, and a representative screen-reader path pass;
   record what was tested rather than claiming general conformance.
7. Repeated elements share components and tokens, and the screen matches the closest existing
   screen of its kind side by side, or, in a new product, stays specific to that product.
8. Every word on screen is a label, the user's data, or a message an action needs.

Compare approved references at the same viewport. Iterate while a difference affects hierarchy,
usability, responsiveness, accessibility, interaction feedback, or the chosen visual direction.

Read [sources.md](references/sources.md) when auditing or changing a factual claim.

*Portions of this skill are modified from Anthropic's Apache-2.0 `frontend-design` Agent Skill.
The notice, the license, and the modifications are recorded in
[references/sources.md](references/sources.md).*
