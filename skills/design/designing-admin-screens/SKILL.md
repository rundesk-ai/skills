---
name: designing-admin-screens
description: Use when building, porting, changing or reviewing a screen staff work in, such as an admin, back office, console or internal tool, even when the request names only a part of it, such as a settings page, a users list or refunds on an order. It supplies one app frame, patterns decided once, measured sizes, and example screens to match. Do not use for a public site, a landing page or a storefront.
---

# Designing admin screens

People work in an admin all day, so every screen should work like the last one: the same frame, the
same way to do each job, the same sizes. Built feature by feature, an admin ends up with three ways to
add a record and four page widths. So settle the frame and the patterns before the first screen, then
hold every screen to them.

## 1. Look at the target

Open these pictures before planning anything.

| Picture | What it shows | Source page |
|---|---|---|
| [list.png](assets/list.png) | the frame, a full list, three rows selected; its tabs, search, filters, sorting and paging work | [list.html](assets/list.html) |
| [settings.png](assets/settings.png) | the settings pages in a column of their own, switches, field groups, a warning, unsaved changes | [settings.html](assets/settings.html) |
| [dialog.png](assets/dialog.png) | the one form for adding and editing | [dialog.html](assets/dialog.html) |
| [panel.png](assets/panel.png) | a bigger form over its list: tabs, unsaved changes, the open row marked | [panel.html](assets/panel.html) |
| [report.png](assets/report.png) | a chart over its table, filters behind one button, a day opened in place | [report.html](assets/report.html) |
| [customer.png](assets/customer.png) | a record people come back to: its sidebar with sections that open, comments and history | [customer.html](assets/customer.html) |
| [record.png](assets/record.png) | one order: items, totals, history, facts; its menu and confirmation are in the code | [record.html](assets/record.html) |
| [theme.png](assets/theme.png) | the same list in another project's colors, with only the variables changed | |

- Read [Examples](references/examples.md) next: weak versions of three of them, with the reasons.
- Don't invent a part that exists. Take it from the project's shared kit first. When the kit lacks one, add
  it there and use it from there: a second copy in one screen is how two looks begin.
- With no kit, start each part from a well-known library the project can use, shadcn/ui's own source first, and
  keep its behavior and its names for variants. Give it this skill's sizes, focus, motion and places. A part of your own needs a
  reason.
- With neither, take [admin.css](assets/admin.css) and [frame.js](assets/frame.js) as they are, and replace
  [shop.js](assets/shop.js), the made-up shop's icons, brand and navigation, with the project's own.
  They hold the full navigation, a section's own column, and the icons-only navigation beside it. Build compact, a
  button that changes the size, radio buttons or a segmented control from the sizes here and in [Navigation](references/navigation.md), in a file of your own.
- Whatever you build with, sizes and states follow [admin.css](assets/admin.css).

## 2. Settle the patterns once

1. Look for the project's pattern table in its docs or its rules file. The owner's own rules win over
   every default here.
2. If there is none, copy [Pattern table](references/pattern-table.md) into the project's docs and
   fill in every row, then point the project's rules file at it. If the project has no rules file, say so
   in your reply.
3. In an existing admin, open its screens first and note how each one does each job. Where two ways
   exist, pick one, and list the screens that must change.
4. When rebuilding an old admin, keep every feature and the flows staff like, such as dropping in pictures. Take the
   look from here.

Match an existing screen only where it follows the table. Copying the nearest screen spreads its
faults.

**A project gets its own look** through the first block of variables in `admin.css`. Leave everything below that
block alone.

| The project chooses | The same in every admin |
|---|---|
| Brand color, neutrals, font, corner radius | Heights of bars, rows and controls |
| Light or dark navigation, the logo | Spacing, insets and what lines up with what |
| The sections and their order | Where the title, tabs, main button, paging and Save sit |
| What fills each part of the frame, and which fields, columns and actions a screen has | How focus, selection, help, warnings and saving look and behave |
| | One form for adding and editing |

- Take the brand color from the project's brand guide, site or logo. With none, ask, and use black for the
  main button until there is an answer. The green in the examples belongs to the made-up shop.
- Text on the brand color needs 4.5:1. On a light one use dark text, and a deeper shade of the brand for links,
  ticks, switches and focus edges.
- Where the brand is close to the warning or danger color, mix the selection's tint from gray, so that a
  selected row never looks like a warning.
- Every color comes from a variable, never from a value in a page, so that a dark mode can be added later in one
  place. Build it when the project asks.
- A company, a service or a card shows its real logo in its own colors, sharp at its size, and its initials when it
  has none. An icon never stands for something it doesn't show.

## 3. Build the frame

| Part | Size | What goes in it |
|---|---|---|
| Navigation | 240 wide | the brand in a 56 bar at the top, items 32 high in a softer ink at weight 400, under group names at 12 in weight 600 and full ink, one active item in weight 600 on its gray, the account in a 56 bar at the foot |
| Header | 56, fixed, on every page | the title on the left; the page's actions on the right, the main one last. While a record's sidebar shows its name, a few figures stand in the title's place |
| Second bar | 48, fixed | tabs on the left, with search and a list's filters on the right, a report's period, or a record's state in plain words. Leave it out when a page has none of these |
| Content | the rest | the only part that scrolls |
| Footer | 56, fixed | what acts on the whole page: paging, the selection's actions, or Save. Leave it out when it has no job, and let the content run to the bottom |

- **One inset, 24,** and 16 inside a record's narrow sidebar. The title, first tab, first cell and footer text start on one line. The main
  button, last filter, last cell and last footer button end on another.
- **Bars that meet share a height,** so the brand and header end on one line, and the account and
  footer start on one line.
- **Edge to edge.** Tables, bars and the lines between sections reach both sides at any window width:
  no card around a table, no gray margin, no vertical lines.
- **Nothing already there moves.** Selecting, hovering, saving and opening help use a place kept for them,
  such as the footer. Only what answers a person's own press pushes content down: an error under its field,
  a notice, a row that opens in place.
- **What scrolls has a slim scroll bar over its content,** the page, a wide table, a panel and a block of code alike:
  no track, shown under the pointer and while one scrolls. It takes no width, so the columns stand in the same place
  in a short and in a long list.
- **The footer comes and goes with its job.** A list always has one, for the count and the pager, or the
  count alone when everything fits, without a 0 when it is empty, and settings
  have one for Save. A report has one when it has more than one page. A dashboard and a record at rest have
  none; when something on a record changes, it comes in and takes its height from what scrolls.
- **The navigation shows names.** Full is the default; compact and mini, a second layer, and when tabs do the
  job are in [Navigation](references/navigation.md). Settle its groups before the first screen, and show only
  the sections that are built. Mark the open page and each parent above it.

Use these sizes everywhere:

| Thing | Size |
|---|---|
| Table row; table header | a row is 44, or 56 when it holds a second line; the header is 36 |
| Buttons and fields | 36 in a form or dialog, 32 in a bar or a table. A field in a table keeps the edge it has in a form; only in a bar is the edge lighter. In a form or a table an empty field is found by its edge, so there it is darker than a line between rows |
| Text | 13 in tables, navigation and field labels, 14 in a form's fields and 13 in those of a bar or a table, 12 for table headers and help |
| Titles | 20 for the page, 16 for a dialog, 14 for a group |
| Weight | 500 for labels and buttons, 600 for titles |
| Cell padding | 12 on each side |
| Space in a form | 6 from label to field, 16 between fields, across and down |
| Corners | 4 on controls and notices, 6 on menus and notes, 8 on dialogs, unless the project sets its own |
| Dialog | 512 wide, 24 inset, its buttons under a line |

**On a wide window** a table's columns grow in step and the name takes what is left. Each column
keeps a smallest width that fits its longest value. Settings fields use two
columns, then four once each has 280, never three.

**On a narrow window** the least-needed column leaves first, never the one that tells rows apart, such as Paid
on a list of invoices, and none that a person chose to see. Then the table scrolls sideways in its own area. The name column stays in view, never under
240 wide: give the table a smallest width of its other columns plus 240. Staff work at a desk, so a narrow window must not break a page, but build phone layouts only when the
project asks. `admin.css` has a plain one already.

## 4. Choose each pattern

| Job | Default | Choose otherwise when |
|---|---|---|
| Add and edit a record | one form for both, in the container its size and use call for, as below | never two containers for one kind of record |
| A page's main action | last in the header | never: a button above the table is a second place to look |
| Act on several rows | the footer turns into the selection's bar, in the tint of the selected rows. It covers the rows on this page until the person presses "Select all 248"; a new page, search, filter, order or tab clears it | never |
| Sort | press a column heading; an arrow shows the direction | the order means something of its own, such as a queue |
| Act on one row | the name opens the record; the rest sits in one ⋯ menu, the dangerous one last. With nothing else to do, leave the menu out | one or two actions are used on most rows, such as Decline and Approve: show them as ordinary buttons, the agreeing one last |
| Turn a setting on or off | a switch, in a frame the size of a field | the person picks items from a set: checkboxes |
| Pick one | a select; with more choices than fit on the screen, a field that narrows them as the person types | two or three short choices worth comparing: radio buttons or a segmented control, the same one of the two across the whole admin |
| Save settings | Save in the footer, always enabled, with a count of unsaved changes and a question before leaving with some | a switch in a list row, which saves as it flips |
| Delete, or anything else that is lost for good | a dialog that names the thing and says what will happen, also to what depends on it. Its red button repeats the verb | one press on Undo restores all of it: act at once, and put Undo in the note |
| Show a status | plain text, only on rows that differ from the rest of that tab. Where rows move through states and none is the normal one, such as orders, a State column in plain words, on every tab, because a column that comes and goes moves the others | people work through one status at a time: a tab for each, with a count, after a first tab that holds what they need daily. The owner asked to see it on every row: a column, with the usual value in gray |
| Change a status | the row's menu and the record's page. In a side panel, consider showing the status in gray beside the title | |
| Show one record | its own page, in the shape [Page types](references/pages.md) gives | there is little to read on it: its name opens the form, and its other actions sit in the row's menu |
| Do what customers notice but can be reversed, such as taking a show off sale | a dialog that says what they will notice, with the main button in the brand color | one press on Undo restores all of it: act at once, and put Undo in the note. A setting: Save is the confirmation, and its warning shows from then on |

**Where a form opens** is one choice for each kind of record, the same for adding and editing. Closing it with
changes asks first.

- **A dialog** for a small form: up to about eight fields, with no tabs or uploads.
- **A side panel over the list,** 800 wide, for a bigger form that staff open one after another.
- **A page** for a record that people read and act on, such as an order.

Read the page that fits before you build:

- [Page types](references/pages.md): settings, a side panel, a record's page, a dashboard.
- [Reports and charts](references/reports.md): anything with a chart, or a table of sums.
- [Forms](references/forms.md): the order of fields, which control, errors, switches in a list.
- [Actions](references/actions.md): acting on many rows, Undo or a question, what a delete says, what a save and
  a failed save say, notes that stack, a button at work, the keyboard in a list, and a search box that tells the truth.

Two rules hold on every page. Write an empty value as a dash and zero as zero, because they mean different
things. And keep the frame through every state: loading, none yet, no matches and failed show inside the
content area, and "none yet" and "no matches" are different sentences.

## 5. Help and warnings

**Labels, values and buttons carry the screen.** A sentence belongs in five places: an error, a question before
something happens, a warning, a note that says what happened, and an empty list. Any other needs the owner's word before
you build it. That goes for help behind a [?] too: "This list shows all your products" is no better there. In your reply,
list every sentence you put on a screen, so that the owner can strike one.

Where a person could still go wrong:

1. **Make the label say it.** "Retail shipping" needs no help, and "No end date" in the empty field explains itself.
2. **Ask the owner for a [?]** when no label can, and propose its words. It stands beside the label, opens on hover and
   on keyboard focus, and Escape closes it. Every tooltip opens above what it explains, centered,
   with a small arrow and lines of about one length, and below only when there is no room. Another side needs a reason, such as names beside a navigation shrunk to icons.
3. **A tinted notice with an icon,** info, warning or danger, when they must know it before going on: money,
   access, lost data, or something customers will notice. It is for a state that is on now or an effect about
   to happen, never what is always true.

- A notice about a setting follows what is saved, not the switch. It can take the free place beside its switch.
- A warning about a whole record in a side panel goes in the panel's header, where every tab shows it.
- Never put a sentence under a title, and never leave a real warning as gray text.

## 6. Show what each thing does

- **Clickable:** the pointer, and a light tint on hover.
- **Selected or unsaved:** one tint of the accent color, on the selected rows and on the footer.
- **A button's states:** a shade deeper on hover; pressed 1 down and deeper still; disabled at half strength
  with its own fill, and no hover or press; its hover look while its menu is open; a spinner at work.
- **Dangerous:** red text in a menu, a red button only in the dialog that confirms. What is red always
  asks first; an action with Undo is not red.
- **Needs attention:** colored words, such as "Out of stock". Many people can't tell the colors
  apart, so the words must say it.
- **Focused:** a field's border takes the accent color. Everything else shows focus from the keyboard only, on
  its own edge with a light tint; a filled button gets a fine light line inside, and a tab or a row's name an
  underline in the accent color. Draw no ring or outline. Then press Tab through the whole page, because a part with colors of its
  own can hide the signal.

**What opens, closes or changes place moves,** out as well as in, on the three speeds and the one curve in
`admin.css`. The rest stays still, nothing moves on load, and a second press turns it around. Read
[Motion](references/motion.md) before building anything that opens.

Two traps:

- **A ring appears around a field on a mouse click.** Browsers count a clicked text field as
  `:focus-visible`. Give fields a rule of their own, then click one to check.
- **Checkbox marks turn black.** With `accent-color` the browser picks the mark's color, black on a light
  accent. Draw the mark yourself, then look at a ticked box.

## 7. Remove what has no job

Name the job of each thing on the screen, and take out what has none:

- a badge that says the same on every row, unless the owner asked to see it
- a sentence nobody asked for
- a second title
- two links to the same place
- a button carried over from an old admin that nobody presses

List what you removed in your reply.

## 8. Check the look

You can't see a crooked line or a moving column in the code, so open the screens in a browser.

1. Fill them with real amounts of data: fifty rows, long names, empty values.
2. Take whole-window pictures at 1440 by 900, then at 1920 and 1280, and at 1024 to
   see that nothing breaks. Add 390 when the project asks for phones.
3. Put each beside the closest example, then beside the app's other screens. Fix what differs without
   a reason.
4. Measure the bar heights, both insets and the row heights against section 3. A few pixels are easy
   to miss by eye.
5. Select rows, open help, save, and compare again: nothing may have moved for good.
6. Open and close everything that opens, and press again halfway. Look at the frames between, as
   [Motion](references/motion.md) says.
7. Have an agent that did not build the screens review the pictures, or say in your reply that nobody
   has.

Read [Sources](references/sources.md) when auditing or changing a rule here.
