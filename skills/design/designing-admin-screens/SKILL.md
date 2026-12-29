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
| [list.png](assets/list.png) | the frame, a full list, three rows selected | [list.html](assets/list.html) |
| [settings.png](assets/settings.png) | switches, field groups, a [?], a warning, unsaved changes | [settings.html](assets/settings.html) |
| [dialog.png](assets/dialog.png) | the one form for adding and editing | [dialog.html](assets/dialog.html) |
| [panel.png](assets/panel.png) | a bigger form over its list: tabs, unsaved changes, the open row marked | [panel.html](assets/panel.html) |
| [report.png](assets/report.png) | sums by day, and a day opened in place | [report.html](assets/report.html) |
| [record.png](assets/record.png) | one order: items, totals, history, facts; its menu and confirmation are in the code | [record.html](assets/record.html) |
| [theme.png](assets/theme.png) | the same list in another project's colors, with only the variables changed | |

- Read [Examples](references/examples.md) next: it sets the first three beside weak versions of the same
  screens, with the reasons, and says what to look at in the others.
- Build with the project's shared kit where there is one. When the kit lacks a part, add the part to
  the kit and use it from there: a second copy in one screen is how two looks begin.
- Take sizes and behavior from [admin.css](assets/admin.css).
- With no kit in a project that can use shadcn/ui, start each part from its own source, and keep its
  behavior and its names for variants. Give it the sizes, focus, motion and places this skill sets. A part of your
  own needs a reason, such as one that shadcn/ui doesn't have.
- With neither, start from `admin.css` and [frame.js](assets/frame.js), and take them as they
  are. Replace [shop.js](assets/shop.js), which holds the made-up shop's icons, brand and navigation, with
  the project's own. They hold the full navigation only: build compact, mini, a second column,
  radio buttons or a segmented control from the sizes here and in [Navigation](references/navigation.md).

## 2. Settle the patterns once

1. Look for the project's pattern table in its docs or its rules file. The owner's own rules win over
   every default here.
2. If there is none, copy [Pattern table](references/pattern-table.md) into the project's docs and
   fill in every row, then point the project's rules file at it. If the project has no rules file, say so
   in your reply.
3. In an existing admin, open its screens first and note how each one does each job. Where two ways
   exist, pick one, and list the screens that must change.
4. When porting an old admin, take its features and data and leave its layout.

Match an existing screen only where it follows the table. Copying the nearest screen spreads its
faults.

**What each project chooses, and what stays.** Give a project its own look through the first block of
variables in `admin.css`, and leave everything below that block alone.

| The project chooses | The same in every admin |
|---|---|
| Brand color, neutrals, font, corner radius | Heights of bars, rows and controls |
| Light or dark navigation, the logo | Spacing, insets and what lines up with what |
| The sections and their order | Where the title, tabs, main button, paging and Save sit |
| What fills each part of the frame, and which fields, columns and actions a screen has | How focus, selection, help, warnings and saving look and behave |
| | One form for adding and editing |

Take the brand color from the project's brand guide, its site or its logo. When none of them exists, ask
for it, and until there is an answer use black for the main button. The green in the examples belongs to
the made-up shop.

Text on the brand color needs 4.5:1. On a light brand color use dark text for the main button, and a
deeper shade of the brand for links, ticks, switches and focus edges. Where the brand is close to the
warning or danger color, mix the selection's tint from gray instead, so that a selected row never looks
like a warning.

## 3. Build the frame

| Part | Size | What goes in it |
|---|---|---|
| Navigation | 240 wide | the brand in a 56 bar at the top, items 32 high under group names, one active item, the account in a 56 bar at the foot |
| Header | 56, fixed, on every page | the title on the left; the page's actions on the right, the main one last |
| Second bar | 48, fixed | tabs on the left, with search and filters on the right, or a record's state in plain words. Leave it out when a page has none of these |
| Content | the rest | the only part that scrolls |
| Footer | 56, fixed | what acts on the whole page: paging, the selection's actions, or Save. Leave it out when it has no job, and let the content run to the bottom |

- **One inset, 24.** The title, first tab, first cell and footer text start on one line. The main
  button, last filter, last cell and last footer button end on another.
- **Bars that meet share a height,** so the brand and header end on one line, and the account and
  footer start on one line.
- **Edge to edge.** Tables, bars and the lines between sections reach both sides at any window width:
  no card around a table, no gray margin, no vertical lines.
- **Nothing moves.** Selecting, hovering, saving or opening help never shifts what is already there.
  Give the new thing a place that was reserved for it, such as the footer. Only what answers the person's
  own press may push content down: an error under its field, a notice once a setting is saved, or a row
  that opens in place. A dialog opens in the middle and then keeps its top edge.

**Which pages have a footer.** A list always does: the count and the pager, or the count alone when
everything fits. Settings do, for Save. A report does only when it has more than one page. A dashboard
and a record at rest don't. When something on a record changes, the footer comes in and takes its height
from the scrolling area, so nothing above it moves.

**Navigation comes in three sizes and up to two layers.** Read
[Navigation](references/navigation.md) before choosing anything but the default.

- Full is the default. Compact, 200 wide, suits many sections that people know well, or a second column
  beside it. Mini, 56 wide with icons only, is for a project or a person to choose, and is remembered for
  that person. Never start with mini: people don't know an app's icons on the first day.
- Give a section children in place for up to about seven pages, and a second column for more. Use tabs
  when the pages are views of one thing.
- Mark the open page and each parent above it, at every layer and in every size.
- Settle the whole navigation before the first screen, and show all of it while the admin is being built,
  so its groups and layers can be judged. Take out what isn't built before staff use it.

Use these sizes everywhere:

| Thing | Size |
|---|---|
| Table row; table header | a row is 44, or 56 when it holds a second line; the header is 36 |
| Buttons and fields | 36 in a form or dialog, 32 in a bar or a table. A field in a table keeps the edge it has in a form, at 3:1 or more; only in a bar is the edge lighter |
| Text | 13 in tables, navigation and field labels, 14 in fields, 12 for table headers and help |
| Titles | 20 for the page, 16 for a dialog, 14 for a group |
| Weight | 500 for labels and buttons, 600 for titles |
| Cell padding | 12 on each side |
| Space in a form | 6 from label to field, 16 between fields, across and down |
| Corners | 6 on controls and notices, 12 on dialogs, unless the project sets its own |
| Dialog | 512 wide, 24 inset, its buttons under a line |

**On a wide window** a table's columns grow in step and the name takes what is left; each column
keeps a smallest width that fits its longest value. Settings fields use two columns, then four once
each has 280. Skip three: it breaks four fields into three and one. A group of three or five leaves
its last places empty; order it so that related fields share a row, and stretch nothing to fill the gap.
A switch among fields lines up with the fields themselves, not with their labels, and its label is short
enough for one line.

**On a narrow window** the least-needed column leaves first, never the one that tells rows apart, such as
Paid on a list of invoices, then the table stops shrinking and scrolls
sideways in its own area, while each row keeps its name in view. On a phone the navigation
opens from a button in the header, fields stack, and the text in every field, search and select is 16,
because a phone can zoom the whole page in when someone taps a smaller one.

## 4. Choose each pattern

| Job | Default | Choose otherwise when |
|---|---|---|
| Add and edit a record | one form for both, in the container its size and use call for, as below | never two containers for one kind of record |
| A page's main action | last in the header | never: a button above the table is a second place to look |
| Act on several rows | the footer turns into the selection's bar, in the tint of the selected rows. It covers the rows on this page until the person presses "Select all 248"; a new page, search, filter or tab clears it. An action on many rows puts Undo in its note, or asks first and says how many will really change: "Ship 18 orders?" when 640 are ticked and 18 are ready | never |
| Sort | press a column heading; an arrow shows the direction | the order means something of its own, such as a queue |
| Act on one row | the name opens the record; the rest sits in one ⋯ menu, the dangerous one last. With nothing else to do, leave the menu out | one action is used on most rows: show it as a button |
| Turn a setting on or off | a switch, in a frame the size of a field | the person picks items from a set: checkboxes |
| Pick one | a select; with more choices than fit on the screen, a field that narrows them as the person types | two or three short choices worth comparing: radio buttons or a segmented control, the same one of the two across the whole admin |
| Save settings | Save in the footer, always enabled, with a count of unsaved changes and a question before leaving with some. With none, pressing Save says there is nothing to save | a switch in a list row, which saves as it flips |
| Delete, or anything that can't be undone | a dialog that names the thing and says what will happen, also to what depends on it, such as "Its 40 products stay, without a category". Its red button repeats the verb. When it needs an amount, a reason or a new place for what depends on it, the fields go in the same dialog, and the button says the amount | one press on Undo restores all of it: act at once, and put Undo in the note |
| Show a status | plain text, only on rows that differ from the rest of that tab. Where rows move through states and none is the normal one, such as orders, a State column in plain words, left out of a tab that holds one state | people work through one status at a time: a tab for each, with a count, after a first tab that holds what they need daily. The owner asked to see it on every row: a column, with the usual value in gray |
| Change a status | the row's menu and the record's page | |
| Show one record | its own page, in the shape [Page types](references/pages.md) gives | there is little to read on it: its name opens the form, and its other actions sit in the row's menu |
| Do what customers notice but can be reversed, such as taking a show off sale | a dialog that says what they will notice, with the main button in the brand color | one press on Undo restores all of it: act at once, and put Undo in the note |

**Where a form opens** depends on how big it is and how people use it. Choose once for each kind of
record, and use the choice for both adding and editing.

- **A dialog** for a small form: up to about eight fields, with no tabs or uploads.
- **A side panel over the list** for a bigger form that staff open one after another, such as products.
  The list stays where it was. Make the panel 800 wide, with tabs for its parts and an address of its own.
  Its footer follows the page's rule: it comes in with Cancel and Save once something changed, and is
  there from the start for a new record. Mark the open row in the list behind. Read
  [A side panel](references/pages.md#a-side-panel) before building one.
- **A page** for a record that people read and act on, such as an order.

Closing any of them with changes asks first.

**Order a form's fields for the person filling it in,** not by the table's columns.

- Fields that belong together share a row: starts with ends, arrives with leaves, date with due. Move a
  field that would come between them.
- Never ask for what the system already knows or works out, such as when a record last changed or how
  many orders a customer has. Show it on the record instead.

**A switch may sit in a list row** only when flipping it back undoes everything, it changes that row
alone, and no customer sees, pays or receives anything because of it. Otherwise it belongs in the
dialog or on the record's page, behind Save.

**A side panel, a record's page, a dashboard and a report** each have a set shape in the same frame. Read
[Page types](references/pages.md) before building one.

**Say what was saved.** While it works, a button shows a real spinner: in its icon's place, or in its
label's when it has no icon. Its width stays, and it takes no second press. Then a
short note above the footer names what changed, and takes the place of the note before it. When saving fails, put the control back, keep what
was typed, and leave a note with the reason until it is closed.

**The search box and the filters always say what the list shows.** Keep both in the address, so that a link
or Back changes them together. A box that still says "fork" over all 177 rows lets someone archive the lot.

**Say what is wrong with a field once,** under that field, and refuse a pair that can't be, such as an end
before its start. When the form has tabs, mark the tab it is on
and open the first one with an error.

**Undo takes the place of a question** only when it brings back everything, also outside the screen. A
charged card or a sent email can't be taken back, so "Mark as shipped" asks. The note keeps its Undo until
the undo has worked, and when it failed says what it is about: "177 products archived. Not undone, try
again." An undo never puts the old state over what someone has changed since, and says so when
it skipped a row: "175 of 177 products are back. 2 were changed since." A full undo needs no note.

**Write an empty value as a dash, and zero as zero.** They mean different things to the person who reads
the column.

**Keep the frame through every state.** Loading, none yet, no matches and failed each show inside the
content area, under the same bars. Say "none yet" and "no matches" in different sentences.

## 5. Help and warnings

Pick by what the person risks:

1. **Nothing,** when the label is clear. This is most fields.
2. **A [?] beside the label,** when a person would otherwise have to ask someone. It opens on hover and
   on keyboard focus, and Escape closes it.
3. **A tinted notice with an icon,** when they must know it before going on: money, access, lost data,
   or something customers will notice. Use info, warning or danger. A notice about a setting follows what
   is saved, not the switch, so it stays until Save has worked. A warning about one switch can take
   the free place beside it, where it moves nothing when it appears. A warning about a whole record in a
   side panel goes in the panel's header, where every tab shows it.

What is always true, such as which orders a price applies to, goes behind a [?]. A notice is for a
state that is on now or an effect about to happen.

Never put a sentence under a title to say what the page is for, and never leave a real warning as gray
text.

## 6. Show what each thing does

- **Clickable:** the pointer, and a light tint on hover.
- **Selected or unsaved:** one tint of the accent color, on the selected rows and on the footer.
- **A button's states:** hover is a shade deeper, in 120 ms. Pressed goes 1 down and a shade deeper still.
  Disabled keeps its own fill at half strength, with no hover or press. While its menu is open, a button
  keeps its hover look. At work it keeps its full color, with a spinner.
- **Dangerous:** red text in a menu, a red button only in the dialog that confirms. What is red always
  asks first; an action with Undo is not red.
- **Needs attention:** colored words, such as "Out of stock". Many people can't tell the colors
  apart, so the words must say it.
- **Focused:** a field's border takes the accent color. Any other control shows focus only from the
  keyboard, on its own edge with a light tint; a filled button gets a fine light line inside, and a tab
  or a row's name is underlined in the accent color. Draw no ring or outline around anything. Then
  press Tab through the whole page, because a part with colors of its own, such as the navigation, can
  hide the signal.

**Let what opens, closes or changes place move,** out as well as in: a panel slides in from its edge and
back, a menu drops from its button, a fold grows and shrinks. Use the three speeds and the one curve in
`admin.css`. The list behind, headings and columns stay still, nothing moves when a page loads, and nobody
waits: a second press turns the movement around. Read [Motion](references/motion.md) before building
anything that opens.

Two traps:

- **A ring appears around a field on a mouse click.** Browsers count a clicked text field as
  `:focus-visible`, so a shared `:focus-visible` ring is not only for the keyboard. Give fields a rule
  of their own, then click one to check.
- **Checkbox marks turn black.** `accent-color` lets the browser pick the mark's color, and it picks
  black on a light accent. Draw the mark yourself, then look at a ticked box.

## 7. Remove what has no job

Name the job of each thing on the screen, and take out what has none:

- a badge that says the same on every row, unless the owner asked to see it
- a second title
- two links to the same place
- a button carried over from an old admin that nobody presses

List what you removed in your reply.

## 8. Check the look

You can't see a crooked line or a moving column in the code, so open the screens in a browser.

1. Fill them with real amounts of data: fifty rows, long names, empty values.
2. Take whole-window pictures at 1440 by 900, then at 1920, 1280 and 390 wide.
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
